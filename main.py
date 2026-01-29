from loader.data_loader import DataLoader
from cleaner.data_cleaner import DataCleaner
from validator.data_validator import DataValidator
from analyzer.data_analyzer import DataAnalyzer

def run_pipeline():
    loader = DataLoader("data/raw")
    cleaner = DataCleaner()
    validator = DataValidator()
    analyzer = DataAnalyzer()

    for raw in loader.load_all_files():
        try:
            clean = cleaner.clean(raw)
            validator.validate(clean)
            analyzer.analyze(clean)
        except Exception:
            continue

    report = analyzer.report()
    print(report)

    # 📊 Visualizations
    analyzer.plot_top_5_channels()
    analyzer.plot_sales_share()
    analyzer.plot_monthly_trend()

if __name__ == "__main__":
    run_pipeline()
