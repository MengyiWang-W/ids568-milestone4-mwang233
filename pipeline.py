import argparse
import os
import time
import logging
import shutil
import ray


def parse_args():
    parser = argparse.ArgumentParser(description="Distributed feature engineering pipeline using Ray")
    parser.add_argument("--input", type=str, default="data", help="Input directory containing parquet files")
    parser.add_argument("--output", type=str, default="output", help="Output directory for results")
    return parser.parse_args()


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    return logging.getLogger(__name__)


def add_features(batch):
    """
    Feature engineering step executed on distributed batches.
    """
    batch = batch.copy()

    batch["total_price"] = batch["amount"] * batch["quantity"]
    batch["discount_amount"] = batch["amount"] * batch["discount_pct"]

    return batch


def run_pipeline(input_dir, output_dir, logger):

    start = time.time()

    try:

        logger.info("Initializing Ray...")
        ray.init(ignore_reinit_error=True)

        logger.info("Scanning input directory...")

        parquet_files = [
            os.path.join(input_dir, f)
            for f in sorted(os.listdir(input_dir))   # deterministic order
            if f.endswith(".parquet")
        ]

        if not parquet_files:
            raise ValueError("No parquet files found in input directory")

        logger.info(f"Found {len(parquet_files)} parquet files")

        logger.info("Reading dataset with Ray Data...")
        ds = ray.data.read_parquet(parquet_files)

        logger.info("Applying feature engineering transformations...")
        ds = ds.map_batches(add_features)

        logger.info("Running aggregation step...")

        grouped = ds.groupby("customer_age").aggregate(
            ray.data.aggregate.Mean("total_price", alias_name="avg_spent"),
            ray.data.aggregate.Sum("total_price", alias_name="total_spent"),
            ray.data.aggregate.Count(alias_name="transaction_count"),
        )

        if os.path.exists(output_dir):
            logger.info("Removing existing output directory")
            shutil.rmtree(output_dir)

        logger.info("Writing output dataset...")
        grouped.write_parquet(output_dir)

        runtime = time.time() - start
        logger.info(f"Pipeline finished successfully in {runtime:.2f} seconds")

    except Exception as e:

        logger.error("Pipeline execution failed")
        logger.exception(e)

        raise

    finally:

        logger.info("Shutting down Ray")
        ray.shutdown()


if __name__ == "__main__":

    args = parse_args()
    logger = setup_logging()

    run_pipeline(args.input, args.output, logger)