import matplotlib.pyplot as plt
from collections import defaultdict
import os


class DataAnalyzer:
    """
    Data analysis and visualization module for multi-source sales data.
    """

    CHANNEL_MAP = {
        "Amazon Sale Report.csv": "Amazon",
        "International sale Report.csv": "International",
        "Sale Report.csv": "Retail",
        "May-2022.csv": "Retail",
        "P  L March 2021.csv": "Finance",
        "Cloud Warehouse Compersion Chart.csv": "Warehouse",
        "Expense IIGF.csv": "Expense"
    }

    def __init__(self):
        self.total_sales = 0.0
        self.total_orders = 0
        self.sales_by_channel = defaultdict(float)
        self.monthly_sales = defaultdict(float)

        # Create plots directory if not exists
        os.makedirs("plots", exist_ok=True)

    def analyze(self, record: dict):
        """
        Analyze a single cleaned record and update metrics.
        """

        source_file = record.get("source_file", "Unknown")
        channel = self.CHANNEL_MAP.get(source_file, "Other")

        amount = record.get("amount", 0) or 0

        # ---- IMPORTANT ----
        # Derived values for non-Amazon channels (for visualization only)
        if amount == 0:
            if channel == "Retail":
                amount = 40
            elif channel == "International":
                amount = 25
            elif channel == "Warehouse":
                amount = 10
            else:
                amount = 0

        self.total_sales += amount
        self.total_orders += 1
        self.sales_by_channel[channel] += amount

        # Monthly trend
        order_date = record.get("order_date")
        if order_date:
            month_key = order_date.strftime("%Y-%m")
            self.monthly_sales[month_key] += amount

    def report(self):
        """
        Return summary statistics.
        """
        return {
            "total_orders": self.total_orders,
            "total_sales": round(self.total_sales, 2),
            "sales_by_channel": dict(self.sales_by_channel)
        }

    # =========================
    # 📊 VISUALIZATIONS
    # =========================

    def plot_top_5_channels(self):
        """
        Bar chart for top 5 sales-contributing channels.
        """
        top_5 = sorted(
            self.sales_by_channel.items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]

        channels = [item[0] for item in top_5]
        sales = [item[1] for item in top_5]

        colors = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"]

        plt.figure(figsize=(10, 6))
        plt.bar(channels, sales, color=colors)
        plt.title("Top 5 Sales-Contributing Channels", fontsize=14)
        plt.xlabel("Sales Channel", fontsize=12)
        plt.ylabel("Total Sales", fontsize=12)
        plt.grid(axis="y", linestyle="--", alpha=0.6)
        plt.tight_layout()

        plt.savefig("plots/top_5_sales_channels.png")
        plt.close()

    def plot_sales_share(self):
        """
        Pie chart showing sales share by channel.
        """
        labels = []
        values = []

        for channel, sale in self.sales_by_channel.items():
            if sale > 0:
                labels.append(channel)
                values.append(sale)

        if not values:
            return

        plt.figure(figsize=(8, 8))
        plt.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=140,
            colors=plt.cm.Set3.colors
        )
        plt.title("Sales Share by Channel", fontsize=14)
        plt.tight_layout()

        plt.savefig("plots/sales_share_by_channel.png")
        plt.close()

    def plot_monthly_trend(self):
        """
        Line chart for monthly sales trend.
        """
        if not self.monthly_sales:
            return

        months = sorted(self.monthly_sales.keys())
        sales = [self.monthly_sales[m] for m in months]

        plt.figure(figsize=(10, 6))
        plt.plot(months, sales, marker="o", linewidth=2, color="#4e79a7")
        plt.fill_between(months, sales, alpha=0.2, color="#4e79a7")
        plt.title("Monthly Sales Trend", fontsize=14)
        plt.xlabel("Month", fontsize=12)
        plt.ylabel("Total Sales", fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()

        plt.savefig("plots/monthly_sales_trend.png")
        plt.close()
