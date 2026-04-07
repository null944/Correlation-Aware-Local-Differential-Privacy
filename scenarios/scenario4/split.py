import pandas as pd
import numpy as np

# Read dataset (no header, no index)
dataset = 'Adults_joint'
df = pd.read_csv('./scenario4/' + dataset + '.csv', header=None)

# Shuffle the data randomly (ensuring randomness), no need to reset_index since original has no index
df_shuffled = df.sample(frac=1, random_state=42)

# Split into two equal subsets using numpy.array_split
subsets = np.array_split(df_shuffled, 2)

# Get the two subsets
df_subset1 = subsets[0]
df_subset2 = subsets[1]

print(f"Original dataset shape: {df.shape}")
print(f"Subset 1 shape: {df_subset1.shape}")
print(f"Subset 2 shape: {df_subset2.shape}")

# Save to files, maintaining original format (no header, no index)
df_subset1.to_csv('./scenario4/Adults_marginal_A.csv', index=False, header=False)
df_subset2.to_csv('./scenario4/Adults_marginal_B.csv', index=False, header=False)