import argparse
import re
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.labels import DEFAULT_CATEGORY, map_issue_to_category

WHITESPACE_RE = re.compile(r"\s+")
REDACTION_RE = re.compile(r"(?:\b[xX]{2,}\b)+")


def clean_narrative(text):
    """Deterministic text normalization shared across training and inference."""
    normalized = REDACTION_RE.sub(" [REDACTED] ", str(text))
    normalized = WHITESPACE_RE.sub(" ", normalized).strip()
    return normalized


def normalize_columns(df):
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
    return df


def preprocess_dataframe(df, min_chars=20, sample_size=None, seed=42):
    df = normalize_columns(df)

    required = {"narrative", "issue"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    # Keep only rows with non-empty narrative and issue
    df = df[df["narrative"].notna() & df["issue"].notna()].copy()
    df["clean_text"] = df["narrative"].map(clean_narrative)
    df = df[df["clean_text"].str.len() >= min_chars].copy()

    # Map raw issues to locked categories while preserving raw_issue for audit/error analysis
    df["raw_issue"] = df["issue"].astype(str).str.strip()
    df["label"] = df["raw_issue"].map(map_issue_to_category)

    # Deduplicate exact cleaned narratives to reduce train/test leakage
    df = df.drop_duplicates(subset=["clean_text"]).copy()

    if sample_size is not None and sample_size < len(df):
        df = df.sample(n=sample_size, random_state=seed).copy()

    keep_cols = [
        c
        for c in ["date", "product", "company", "raw_issue", "label", "clean_text"]
        if c in df.columns
    ]
    return df[keep_cols].reset_index(drop=True)


def save_splits(df, output_dir, seed=42):
    output_dir.mkdir(parents=True, exist_ok=True)

    # Stratified 80/10/10 split; swap to time-based split once date parsing is verified
    train_df, temp_df = train_test_split(
        df,
        test_size=0.2,
        stratify=df["label"],
        random_state=seed,
    )
    val_df, test_df = train_test_split(
        temp_df,
        test_size=0.5,
        stratify=temp_df["label"],
        random_state=seed,
    )

    train_df.to_parquet(output_dir / "train.parquet", index=False)
    val_df.to_parquet(output_dir / "val.parquet", index=False)
    test_df.to_parquet(output_dir / "test.parquet", index=False)

    other_share = (df["label"] == DEFAULT_CATEGORY).mean() * 100
    print(f"Saved splits to {output_dir} (total={len(df):,}, 'Other'={other_share:.2f}%)")
    print(df["label"].value_counts().to_string())


def parse_args():
    parser = argparse.ArgumentParser(description="Preprocess CFPB complaints dataset.")
    parser.add_argument("--input", type=Path, required=True, help="Path to raw complaints CSV.")
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed"))
    parser.add_argument("--min-chars", type=int, default=20)
    parser.add_argument(
        "--sample-size",
        type=int,
        default=None,
        help="Optional row cap for fast dev runs.",
    )
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main():
    args = parse_args()
    raw_df = pd.read_csv(args.input, low_memory=False)
    processed_df = preprocess_dataframe(
        raw_df,
        min_chars=args.min_chars,
        sample_size=args.sample_size,
        seed=args.seed,
    )
    save_splits(processed_df, args.output_dir, seed=args.seed)


if __name__ == "__main__":
    main()
