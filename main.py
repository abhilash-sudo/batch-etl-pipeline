import logging
import sys
from src.generate_data import generate_data
from src.etl import run_pipeline
from src.analysis import analyze_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

def main():
    try:
        logger.info("Starting Batch ETL Pipeline...")
        
        # Step 1: Generate Data
        logger.info(">> Step 1: Generating Data")
        generate_data()
        
        # Step 2: ETL
        logger.info(">> Step 2: Running ETL Process")
        run_pipeline()
        
        # Step 3: Analysis
        logger.info(">> Step 3: Running Analysis")
        analyze_data()
        
        logger.info("Pipeline completed successfully!")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
