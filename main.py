"""
Main ETL Pipeline Orchestrator
Runs Extract → Transform → Load in sequence
"""

import extract
import transform
import load
from datetime import datetime
import sys

def run_etl_pipeline():
    """Run the complete ETL pipeline."""
    
    start_time = datetime.now()
    
    print("\n" + "="*70)
    print(" STOCK ETL PIPELINE - STARTING")
    print("="*70)
    print(f"Start Time: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Phase 1: Extract
        extract_file = extract.run_extraction()
        if not extract_file:
            print(" Extraction failed. Stopping pipeline.")
            return False
        
        # Phase 2: Transform
        transform_file = transform.run_transformation()
        if not transform_file:
            print(" Transformation failed. Stopping pipeline.")
            return False
        
        # Phase 3: Load
        load_success = load.run_loading()
        if not load_success:
            print(" Loading failed.")
            return False
        
        # Success!
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("\n" + "="*70)
        print(" ETL PIPELINE COMPLETED SUCCESSFULLY!")
        print("="*70)
        print(f"End Time: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Total Duration: {duration}")
        print("="*70)
        
        return True
        
    except Exception as e:
        print(f"\n Pipeline failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_etl_pipeline()
    sys.exit(0 if success else 1)