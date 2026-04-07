import matplotlib.pyplot as plt
import numpy as np

# Set global font to Times New Roman
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'stix'

# Experimental data
domain_collected = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
uncertainty_time = [192.54230511407405, 770.1692204562962, 1732.8807460266667, 3080.676881825185, 4813.557627851851, 6931.522984106667,9434.572950589627,12322.70752730074,15595.926714239999,19254.230511407404]
pertubation_time = [3.4000026062130927e-06, 3.310025203973055e-06, 3.23000131174922e-06, 3.290013410151005e-06, 3.490014933049679e-06, 3.259989898651838e-06,3.2900250516831873e-06,3.3500022254884242e-06,3.2299896702170374e-06,3.4000026062130927e-06]
plt.figure(figsize=(8, 6))

x_pos = np.arange(len(domain_collected))
width = 0.6

# Calculate the height of the upper bars (TSP - UP)
upper_part = [pertubation_time[i] - uncertainty_time[i] for i in range(len(domain_collected))]

# Create stacked bar chart - using specified colors
bars_bottom = plt.bar(x_pos, uncertainty_time, width, alpha=1, color=[0.6235, 0, 0],
                     edgecolor='navy', linewidth=1.5, label='Inherent UQ Time')
bars_top = plt.bar(x_pos, upper_part, width, bottom=pertubation_time, alpha=1, 
                  color=[0.0, 0.227, 0.459], edgecolor='navy', linewidth=1.5, 
                  label='Perturb Recalib Time')

plt.xlabel('Domain Size ($\\times10^2$)', fontsize=28, fontfamily='Times New Roman')
plt.ylabel('Time/s', fontsize=28, fontfamily='Times New Roman')

# Set x-axis labels to 1,2,...,10
x_labels = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
plt.xticks(x_pos, x_labels)

plt.grid(True, alpha=0.3, axis='y')

# Set legend
plt.legend(prop={'family': 'Times New Roman', 'size': 22}, 
           frameon=True, edgecolor='black', facecolor='white', loc='upper left')

# Set axis ticks
plt.tick_params(axis='both', which='major', labelsize=28, direction='in')

# Ensure x-axis tick labels use Times New Roman font
for label in plt.gca().get_xticklabels():
    label.set_fontfamily('Times New Roman')

# Set y-axis to use scientific notation
plt.ticklabel_format(axis='y', style='sci', scilimits=(0,0))
plt.gca().yaxis.get_offset_text().set_fontsize(28)

# Set appropriate y-axis range
max_total_time = max(uncertainty_time)
plt.ylim(bottom=0, top=max_total_time * 1.1)

# Set x-axis range to make the chart look more compact
plt.xlim(left=-0.5, right=len(domain_collected)-0.5)

plt.tight_layout()
plt.show()