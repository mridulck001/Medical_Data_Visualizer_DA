# Medical Data Visualizer

This project loads `medical_examination.csv`, computes an `overweight` flag (BMI > 25), normalizes cholesterol and glucose to binary indicators, and produces two visualizations:

- `catplot.png` — categorical bar plots showing counts of `cholesterol`, `gluc`, `smoke`, `alco`, `active`, and `overweight`, split by `cardio`.
- `heatmap.png` — correlation heatmap of cleaned numerical features (outliers removed by quantiles and invalid blood pressure rows excluded).

## Requirements

- Python 3.8+
- pandas, matplotlib, seaborn, numpy

Install dependencies:
```
pip install pandas matplotlib seaborn numpy
```

Run the script:
```
python main.py
```

Outputs
- `catplot.png`
- `heatmap.png`

Notes
- The script computes BMI as weight (kg) / (height (m))^2 and sets `overweight` to `1` when BMI > 25, otherwise `0`.
- `medical_data_visualizer.py` contains `prepare_data()`, `draw_cat_plot()`, and `draw_heat_map()` helpers used by `main.py`.
