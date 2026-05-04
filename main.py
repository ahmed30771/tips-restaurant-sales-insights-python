from src.data_analyzer import analyze_data

if __name__=="__main__":
    path = "data/tips.csv"
    md_path = "insights.md"
    analyze_data(md_path, path)
