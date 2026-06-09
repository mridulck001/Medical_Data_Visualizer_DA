import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


def prepare_data(df: pd.DataFrame) -> pd.DataFrame:
	"""Return a copy of `df` with `overweight` computed and some fields normalized.

	- `overweight` is 1 when BMI > 25, otherwise 0. BMI = weight(kg) / (height(m))^2.
	- `cholesterol` and `gluc` are normalized to 0 (good) / 1 (bad).
	"""
	df = df.copy()
	df['overweight'] = ((df['weight'] / ((df['height'] / 100) ** 2)) > 25).astype(int)
	df['cholesterol'] = df['cholesterol'].apply(lambda x: 0 if x == 1 else 1)
	df['gluc'] = df['gluc'].apply(lambda x: 0 if x == 1 else 1)
	return df


def draw_cat_plot(df: pd.DataFrame, out_path: str = "catplot.png") -> None:
	"""Create and save a categorical bar plot showing counts of selected features split by `cardio`."""
	df_cat = pd.melt(
		df,
		id_vars=['cardio'],
		value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
	)
	df_cat = df_cat.groupby(['cardio', 'variable', 'value'], as_index=False).size()
	df_cat.rename(columns={'size': 'total'}, inplace=True)

	g = sns.catplot(x='variable', y='total', hue='value', col='cardio', data=df_cat, kind='bar')
	g.fig.tight_layout()
	g.fig.savefig(out_path)
	plt.close(g.fig)


def draw_heat_map(df: pd.DataFrame, out_path: str = "heatmap.png") -> None:
	"""Clean the data, compute correlation matrix, and save a heatmap image."""
	df_heat = df[
		(df['ap_lo'] <= df['ap_hi']) &
		(df['height'] >= df['height'].quantile(0.025)) &
		(df['height'] <= df['height'].quantile(0.975)) &
		(df['weight'] >= df['weight'].quantile(0.025)) &
		(df['weight'] <= df['weight'].quantile(0.975))
	]

	corr = df_heat.corr()
	mask = np.triu(np.ones_like(corr, dtype=bool))

	fig, ax = plt.subplots(figsize=(12, 10))
	sns.heatmap(
		corr,
		mask=mask,
		annot=True,
		fmt='.1f',
		center=0,
		square=True,
		linewidths=0.5,
		cbar_kws={'shrink': 0.5},
		ax=ax
	)
	fig.tight_layout()
	fig.savefig(out_path)
	plt.close(fig)

