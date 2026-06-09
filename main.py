from medical_data_visualizer import prepare_data, draw_cat_plot, draw_heat_map
import pandas as pd


CSV_PATH = "medical_examination.csv"


def main():
	try:
		df = pd.read_csv(CSV_PATH)
	except FileNotFoundError:
		print(f"CSV file not found: {CSV_PATH}")
		return

	df = prepare_data(df)
	draw_cat_plot(df, out_path="catplot.png")
	draw_heat_map(df, out_path="heatmap.png")
	print("Saved: catplot.png, heatmap.png")


if __name__ == "__main__":
	main()

