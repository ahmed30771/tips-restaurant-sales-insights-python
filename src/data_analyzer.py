import pandas as pd
import os
try:
    from charts import barchart
except:
    from .charts import barchart


class DataAnalyzer:
    def __init__(self, filepath, md_f):
        """
        Initialize the Data Analyzer.

        Args
        -------
        filepath: str
            File path of CSV file
        md_f: TextIO
            A file object opened in write mode (e.g., open("data.txt", "w")).
        """

        self.filepath = filepath
        self.df: pd.DataFrame= self.load_data()
        self.md_f = md_f

    def load_data(self):
        try:
            df = pd.read_csv(os.path.abspath(self.filepath))
            return df
        except FileNotFoundError:
            print("File path or url does not exists")

    def data_overview(self):
        """
        Overview the data count rows & columns, find & drop the missing values and record in markdown file.
        """
        # Dataset size
        rows, cols = self.df.shape

        # Add text in markdown file
        self.md_f.write("# Sales Data Analysis\n\n")
        self.md_f.write("## Dataset Overview\n\n")
        self.md_f.write(f"- **Rows:** {rows}\n\n")
        self.md_f.write(f"- **Columns:** {cols}\n\n")

        # Missig values in dataset
        missing = pd.DataFrame(self.df.isnull().sum(), columns=["Missing"])
        total_missing = self.df.isnull().sum().sum()

        if total_missing == 0:
            self.md_f.write(f"- There is no missing values in dataset\n\n")
        else:
            self.df = self.df.dropna()

            # Add text in markdown file
            self.md_f.write(f"- There are {total_missing} missing values in dataset\n\n")
            self.md_f.write(f"{missing.to_markdown()}\n\n")


    def spending_behavior_analysis(self):
        """
        Analyze the overall spending behaviour average, maximum and minimum bills and record in markdown file
        """
        avg_bill = round(self.df["total_bill"].mean(), 2)
        high_bill = round(self.df["total_bill"].max(), 2)
        low_bill = round(self.df["total_bill"].min(), 2)

        # Add text in markdown file
        self.md_f.write("## Spending Behaviour\n\n")
        self.md_f.write(f"- **Average Bill:** {avg_bill}\n\n")
        self.md_f.write(f"- **Highest Bill:** {high_bill}\n\n")
        self.md_f.write(f"- **Lowest Bill:** {low_bill}\n\n")

    def day_wise_sales_analysis(self):
        """
        Day-wise average sales analysis with barchart and record in markdown file.
        """
        days_avg_sale = pd.DataFrame(self.df.groupby("day")["total_bill"].mean().sort_values(ascending=False))
        days_avg_sale = days_avg_sale.reset_index()
        days_avg_sale.index = days_avg_sale.index + 1
        days_avg_sale.columns = ["day", "average_bill"]
        days_avg_sale = days_avg_sale.round(2)
        
        # Add text in markdown file
        self.md_f.write("## Day-wise Sales Analysis\n\n")
        self.md_f.write(f"- Highest Average Sales is on **{days_avg_sale["day"].iloc[0]}**\n\n")
        self.md_f.write(f"- Lowest Average Sales is on **{days_avg_sale["day"].iloc[-1]}**\n\n")

        # Make barchart of day wise average sales
        barchart(
            labels=days_avg_sale["day"],
            values=days_avg_sale["average_bill"],
            x_label="Days",
            y_label="Average Bills",
            title="Day-wise Average Sales",
            save_path="images/average_sales_by_days.svg"
            )
        
        # Add chart in markdown file
        self.md_f.write(f"![chart](images/average_sales_by_days.svg)\n\n")
    
    def meal_time_analysis(self):
        """
        Analyze the total and average sales on different meal times with barcharts and record in markdown file.
        """
        # Meal times average sales
        meal_time_avg = pd.DataFrame(self.df.groupby("time")["total_bill"].mean().sort_values(ascending=False)).round(2)
        meal_time_avg.columns = ["average_bill"]
        meal_time_avg.reset_index(inplace=True)
        meal_time_avg.index = meal_time_avg.index + 1

        # Add text in markdown file
        self.md_f.write("## Meal Time Analysis\n\n")
        self.md_f.write(f"- **{meal_time_avg["time"].iloc[0]}** time have higher average spending\n\n")
        self.md_f.write(f"- **{meal_time_avg["time"].iloc[1]}** time have lower average spending\n\n")

        # Make barchart of meal times average sales
        barchart(
            labels=meal_time_avg["time"],
            values=meal_time_avg["average_bill"],
            x_label="Meal Times",
            y_label="Average Bills",
            title="Meal Times Average Sales",
            save_path="images/meal_times_avg_sales.svg"
            )

        # Add chart in markdown file
        self.md_f.write(f"![chart](images/meal_times_avg_sales.svg)\n\n")


        # Meal times total sales
        meal_time_total = pd.DataFrame(self.df.groupby("time")["total_bill"].sum().sort_values(ascending=False)).round(2)
        meal_time_total.columns = ["total_bill"]
        meal_time_total.reset_index(inplace=True)
        meal_time_total.index = meal_time_total.index + 1

        # Add text in markdown file
        self.md_f.write(f"- **{meal_time_total["time"].iloc[0]}** time have highest total bills\n\n")
        self.md_f.write(f"- **{meal_time_total["time"].iloc[1]}** time have lowest total bills\n\n")

        # Make barchart of meal times total sales
        barchart(
            labels=meal_time_total["time"],
            values=meal_time_total["total_bill"],
            x_label="Meal Times",
            y_label="Average Bills",
            title="Meal Times Average Sales",
            save_path="images/meal_times_total_sales.svg"
            )

        # Add chart in markdown file
        self.md_f.write(f"![chart](images/meal_times_total_sales.svg)\n\n")

    
    def customer_behavior_analysis(self):
        """
        Analysis the customer behavior effect the spending like Smoker Vs Non-Smoker and Male Vs Female total & average sales and record in markdown file.
        """
        # Smoker Vs Non-Smoker total sales
        smokers_total_bills = self.df.groupby("smoker")["total_bill"].sum().round(2)

        # Make barchart of Smoker Vs Non-Smoker total sales
        barchart(
            labels=smokers_total_bills.index,
            values=smokers_total_bills.values,
            x_label="Smoker",
            y_label="Total Bills",
            title="Smoker VS Non-Smoker Total Bill",
            save_path="images/smoker_vs_non-smoker_total.svg"
            )

        # Smoker Vs Non-Smoker total sales difference in percentage
        smokers_total_bills_pct = round(smokers_total_bills/(smokers_total_bills.sum()) * 100)
        spend_diff_pct = abs(smokers_total_bills_pct["No"] - smokers_total_bills_pct["Yes"])
        if smokers_total_bills["No"] > smokers_total_bills["Yes"]:
            msg = f"Non-Smokers total spending is {spend_diff_pct}% more than Non-Smokers."
        elif smokers_total_bills["No"] < smokers_total_bills["Yes"]:
            msg = f"Smokers total spending is {spend_diff_pct}% more than Non-Smokers."
        else:
            msg = "No difference between total spending of Non-Smokers and Smokers spending."

        # Add text in markdown file
        self.md_f.write("## Customer Behavior\n\n")
        self.md_f.write("### Smoker VS Non-Smoker:\n\n")
        self.md_f.write(f"- {msg}\n\n")
        # Add chart in markdown file
        self.md_f.write(f"![chart](images/smoker_vs_non-smoker_total.svg)\n\n")


        # Smoker Vs Non-Smoker average sales
        smokers_avg_bills = self.df.groupby("smoker")[["total_bill", "size"]].sum()
        smokers_avg_bills = smokers_avg_bills["total_bill"] / smokers_avg_bills["size"]


        # Smoker Vs Non-Smoker average sales difference in percentage
        smokers_avg_bills_pct = round(abs(smokers_avg_bills["No"] - smokers_avg_bills["Yes"])/smokers_avg_bills.max() * 100, 2)
        if smokers_avg_bills["No"] > smokers_avg_bills["Yes"]:
            msg = f"Non-Smokers average spending is {smokers_avg_bills_pct}% more than Non-Smokers."
        elif smokers_avg_bills["No"] < smokers_avg_bills["Yes"]:
            msg = f"Smokers total spending is {smokers_avg_bills_pct}% more than Smokers."
        else:
            msg = "No difference between average spending of Non-Smokers and Smokers spending."

        # Add text in markdown file
        self.md_f.write(f"- {msg}\n\n")
        self.md_f.write(f"\t\tNon-Smokers Average Bill: {round(smokers_avg_bills['No'], 2)}\n\n")
        self.md_f.write(f"\t\tSmokers Average Bill: {round(smokers_avg_bills['Yes'], 2)}\n\n")


        # Male Vs Female total sales
        gender_total_bills = self.df.groupby("sex")["total_bill"].sum().round(2)

        # Make barchart of Male Vs Female total sales
        barchart(
            labels=gender_total_bills.index,
            values=gender_total_bills.values,
            x_label="Gender",
            y_label="Total Bills",
            title="Smoker VS Non-Smoker Total Bill",
            save_path="images/male_vs_female_total.svg"
            )

        # Male Vs Female total sales difference in percentage
        gender_total_bills_pct = round(gender_total_bills/(gender_total_bills.sum()) * 100)
        spend_diff_pct = abs(gender_total_bills_pct["Male"] - gender_total_bills_pct["Female"])
        if gender_total_bills["Male"] > gender_total_bills["Female"]:
            msg = f"Male total spending is {spend_diff_pct}% more than Female."
        elif gender_total_bills["Male"] < gender_total_bills["Female"]:
            msg = f"Female total spending is {spend_diff_pct}% more than Male."
        else:
            msg = f"No difference between total spending of Females and Males spending."

        # Add text in markdown file
        self.md_f.write("### Male VS Female:\n\n")
        self.md_f.write(f"- {msg}\n\n")

        # Add chart in markdown file
        self.md_f.write(f"![chart](images/male_vs_female_total.svg)\n\n")


        # Male Vs Female average sales
        gender_avg_bills = self.df.groupby("sex")[["total_bill", "size"]].sum()
        gender_avg_bills = gender_avg_bills["total_bill"] / gender_avg_bills["size"]

        # Male Vs Female average sales difference in percentage
        gender_avg_bills_pct = round(abs(gender_avg_bills["Male"] - gender_avg_bills["Female"])/gender_avg_bills.max() * 100, 2)
        if gender_avg_bills["Male"] > gender_avg_bills["Female"]:
            msg = f"Male average spending is {gender_avg_bills_pct}% more than Female."
        elif gender_avg_bills["Male"] < gender_avg_bills["Female"]:
            msg = f"Female total spending is {gender_avg_bills_pct}% more than Male."
        else:
            msg = f"No difference between average spending of Male and Female spending."

        # Add text in markdown file
        self.md_f.write(f"- {msg}\n\n")
        self.md_f.write(f"\t\tMale Average Bill: {round(gender_avg_bills['Male'], 2)}\n\n")
        self.md_f.write(f"\t\tFemale Average Bill: {round(gender_avg_bills['Female'], 2)}\n\n")


def analyze_data(md_path: str, filepath: str):
    """
    Convenience function to analyze the sales data and record in markdown file.

    Args
    -------
    md_path: str
        File path of markdown file
    filepath: str
        File path of CSV Data file
    """
    md_f = open(os.path.abspath(md_path), "w", encoding="UTF-8")

    DA = DataAnalyzer(filepath, md_f)
    DA.data_overview()
    DA.spending_behavior_analysis()
    DA.day_wise_sales_analysis()
    DA.meal_time_analysis()
    DA.customer_behavior_analysis()
    
    md_f.close()




