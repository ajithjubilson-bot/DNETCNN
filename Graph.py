import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the datasets
df1 = pd.read_csv('output/ISCXURL_2016_processed.csv')
df2 = pd.read_csv('output/Phishing_Site_URls_processed.csv')
df3 = pd.read_csv('output/Phishstorm_processed.csv')

# Define features of interest
features_of_interest = ['letters_count', 'url_len', 'url_region', 'shortened', 'digits_count', 
                        'abnormal_url', 'root_domain', 'secure_http', 'have_ip', 'special_chars_count']

# Calculate number of rows and columns based on the number of features0.5, label='Dataset 1', bins=20)
    axes[row, col].hist(df2[feature], color='#8e44ad', alpha=0.5, label='Dataset 2', bins=20)
    axes[row, col].hist(df3[feature], color='#8e44ad', alpha=0.5, label='Dataset 3', bins=20)
    axes[row, col].set_title(f'{feature}', fontsize=19, fontweight='bold')
    axes[row, col].set_xlabel('Value', fontweight='bold', fontsize=15)
    axes[row, col].set_ylabel('Frequency', fontweight='bold', fontsize=15)
    axes[row, col].tick_params(axis='x', labelsize=15)
    for tick in axes[row, col].get_xticklabels():
     tick.set_fontweight('bold')  # Make x-ticks bold
# Adjust x-ticks size
    axes[row, col].tick_params(axis='y', labelsize=15)
    for tick in axes[row, col].get_yticklabels():
     tick.set_fontweight('bold')  # Make x-ticks bold
# Remove empty subplots
for i in range(num_features, num_rows * num_cols):
    fig.delaxes(axes.flatten()[i])

plt.tight_layout()
plt.show()
#=================================================

import numpy as np
import pandas as pd
from minisom import MiniSom
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# Load dataset
urls_data = pd.read_csv('Dataset/phishing_site_urls.csv')

# Function to extract features
def extract_features(url):
    features = []
    # Feature 1: Check if URL starts with 'https://'
    features.append(1 if url.startswith('https://') else 0)
    # Feature 2: Check if 'SFH <about:blank>' is present in the URL
    features.append(1 if 'SFH <about:blank>' in url else 0)
    # Feature 3: Check if URL length is greater than 54
    features.append(1 if len(url) > 54 else 0)
    # Feature 4: Check if URL starts with 'http://'
    features.append(1 if url.startswith('http://') else 0).values.tolist())

# Define SOM parameters
som_grid_size = (10, 10)
input_len = 6  # Number of features
sigma = 1.0
learning_rate = 0.5

# Train SOM
som = MiniSom(som_grid_size[0], som_grid_size[1], input_len, sigma=sigma, learning_rate=learning_rate)
som.train_random(X_train, 100)  # Adjust number of iterations as needed

# Feature names
feature_names = ['https://', 'SFH <about:blank>', 'URL length > 54', 'http://', 'SFH <empty>', 'URL length < 54']

# Plotting
fig, axs = plt.subplots(2, 3, figsize=(15, 8), linewidth=4)  # Set linewidth for outer border

# Adjust spacing between subplots
plt.subplots_adjust(wspace=-0.05)

# Create a dummy ScalarMappable object
dummy_cmap = cm.ScalarMappable(cmap='viridis', norm=plt.Normalize(-1, 1))
dummy_cmap.set_array([])

for i in range(2):
    for j in range(3):
        feature_index = i * 3 + j
        axs[i, j].set_title(feature_names[feature_index], fontsize=19, fontweight='bold')
        pcm = axs[i, j].pcolor(som.get_weights()[:,:,feature_index].T, cmap='viridis',linewidth=4)
        axs[i, j].set_xticks([])
        axs[i, j].set_yticks([])
        axs[i, j].tick_params(axis='both', which='major', labelsize=12)
        axs[i, j].set_xlim(0, 10)
        axs[i, j].set_ylim(0, 10)

# Set the colorbar for all subplots
cbar = plt.colorbar(dummy_cmap, ax=axs.ravel().tolist(), location='right', pad=-0.435, shrink=1.2, aspect=37, ticks=np.linspace(-1, 1, 11))
cbar.ax.tick_params(labelsize=20)

plt.tight_layout()
plt.show()
##########################################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

Paid = [99.05,
95.60,
96.54,
96.65,
97.86,
99.14,

]
Unpaid = [98.69,
99.9,
99.24,
99.22,
98.44,
99.05,

]
poi = [98.26,
97.56,
93.25,
93.51,
97.56,
99.08,

]
timo = [99.08,
98.03,
96.16,
96.28,
98,
99.10,

]

Paid_Percentages = [99.05,
95.60,
96.54,
96.65,
97.86,
99.14,

]
Unpaid_Percentages = [98.69,
99.9,
99.24,
99.22,
98.44,
99.05,

n = 6
r = np.arange(n)
width = 0.18

fig, ax = plt.subplots(figsize=(15, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#1B998B'  # Red
color_prec ='#FF8080'  # Blue
color_acc = '#E6B800'   # Orange
color_f1 = '#936FAC'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2.5, edgecolor='k', label='Accuracy')
rects2 = ax.bar(r + width, Unpaid, color=color_prec, width=width, linewidth=2.5, edgecolor='k', label='Precision')
rects3 = ax.bar(r + width * 2, poi, color=color_acc, width=width, linewidth=2.5, edgecolor='k', label='TPR')
rects4 = ax.bar(r + width * 3, timo, color=color_f1, width=width, linewidth=2.5, edgecolor='k', label='F1-Score')

plt.minorticks_on()

plt.xlabel("Method", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(80, 105)
plt.yticks(np.linspace(80, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 2.1, ['CNN-\nBiLSTM',
'CNN-LSTM',
'LSTM',
'RNN',
'CNN',
'Proposed',
], fontsize=22, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()

    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')

ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()

##############################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(14,8))
xlabels = ['CNN-BiLSTM',
'CNN-LSTM',
'LSTM',
'RNN',
'CNN',
'Proposed',
]
#xlabels_new = [label.replace(' ', '\n') for label in xlabels]
A= [0.0025,
0.0032,
0.0061,
0.0063,
0.0085,
0.0018,
]

plt.plot(xlabels, A, color='#b80c09', markerfacecolor='#0b4f6c', markersize=20, marker='p',linewidth=2.5,linestyle='dashed',label='FPR')

label_x = xlabels[-6:]
label_y = A[-6:]
for i, txt in enumerate(label_y):
    ax.annotate(txt, (label_x[i], label_y[i]+(+0.0001)),fontweight="bold",fontsize=18)


ax.spines['right'].set_linewidth(-1)
ax.spines['left'].set_linewidth(2)
ax.spines['top'].set_linewidth(2)  # setting up Y-axis tick color to red
ax.spines['bottom'].set_linewidth(2)	
plt.ylim(0.001,0.009)
plt.yticks(np.linspace(0.001,0.009,5),fontsize=18,fontweight ='bold')
plt.xlabel('Method', fontsize=24,fontweight ='bold',labelpad=17)
plt.xticks(range(6),fontsize=18,rotation=0,fontweight="bold")
plt.legend(['FPR'],fontsize=20,loc='upper left')
plt.show()
###########################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

Paid = [78.59,64.27,85.31,98.89]
Unpaid = [92.68,89.52,93.34,98.74]
poi =[ 85.34,75.85,89.50,98.63]




n = 4
r = np.arange(n)
width = 0.15

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#721817'  # Red
color_prec ='#fa9f42'  # Blue
color_acc =  '#2b4162'  # Orange
color_f1 = '#e36414'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Precision')
rects2 = ax.bar(r + width, Unpaid, color=color_prec, width=width, linewidth=2, edgecolor='k', label='Recall')
rects3 = ax.bar(r + width * 2, poi, color=color_acc, width=width, linewidth=2, edgecolor='k', label='Geometrical Mean')

plt.minorticks_on()

plt.xlabel("Approaches", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(60, 105)
plt.yticks(np.linspace(60, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 1, ['BPNN','NB','DNN','Proposed'], fontsize=21, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')

ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)

ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.title("Without Feature Selection",fontweight='bold',fontsize=25)
plt.show()

##################################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


Paid = [82.55	,64.18,	89.46	,99.03]
Unpaid = [93.87,	89.44	,94.38	,98.98]
poi =[ 88.03	,75.66,	91.89,	99.01]


Paid_Percentages = [82.55	,64.18,	89.46	,99.03]
Unpaid_Percentages =  [93.87,	89.44	,94.38	,98.98]
poi_Percentages =[ 88.03	,75.66,	91.89,	99.01]

n = 4
r = np.arange(n)
width = 0.15

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#386641'  # Red
color_prec ='#c5283d'  # Blue
color_acc =  '#485696'  # Orange
color_f1 = '#e36414'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Precision')
rects2 = ax.bar(r + width, Unpaid, color=color_prec, width=width, linewidth=2, edgecolor='k', label='Recall')
rects3 = ax.bar(r + width * 2, poi, color=color_acc, width=width, linewidth=2, edgecolor='k', label='Geometrical Mean')

plt.minorticks_on()

plt.xlabel("Approaches", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(60, 105)
plt.yticks(np.linspace(60, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 1, ['BPNN','NB','DNN','Proposed'], fontsize=21, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')

ax.spines['bottom'].set_color('black')

ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.title("With Feature Selection",fontweight='bold',fontsize=25)
plt.show()

#############################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

Paid = [58.83,
95.41,
96.77,
88.39,
71.8,
98.12,
99.05,
]
Unpaid = [99,
95.8,
96.73,
94.92,
96.34,
97.31,
99.02,
]
poi = [26.37,
96,
97.51,
83.71,
49.81,
96.33,
98.99,
]

Unpaid_Percentages = [99,
95.8,
96.73,
94.92,
96.34,
97.31,
99.02,
]
poi_Percentages = [26.37,
96,
97.51,
83.71,
49.81,
96.33,
98.99,
]
timo_Percentages = [41.74,
95.91,
97.12,
88.96,
65.67,
95.89,
99,
]

n = 7
r = np.arange(n)
width = 0.18

fig, ax = plt.subplots(figsize=(15, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#2A0944'  # Red
color_prec ='#3FA796'  # Blue
color_acc = '#FEC260'   # Orange
color_f1 = '#A10035'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Accuracy')


plt.minorticks_on()

plt.xlabel("Approach", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(10, 110)
plt.yticks(np.linspace(10, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 2.1, ['LR',
'DT'	,
'RF'	,
'NB'	,
'SVM'	,
'LR+SVC\n+DT'	,
'Proposed'], fontsize=22, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects4, timo_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')


ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()

#########################################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


Paid = [91.13,93.33,97.22,98.23,98.27,98.98,99.07,]
Unpaid = [91.39,93.49,97.30,98.27,98.31,99.1,99.2]
#poi =[ 96.13,95.28 ,90.52,99.03,]
#timo = [95.90,95.18,90.70,99.02,]

Paid_Percentages = [91.13,93.33,97.22,98.23,98.27,98.98,99.07,]
Unpaid_Percentages = [91.39,93.49,97.30,98.27,98.31,99.1,99.2]
#poi_Percentages = [ 96.13,95.28 ,90.52,99.03,]
#timo_Percentages = [95.90,95.18,90.70,99.02,]

n = 7
r = np.arange(n)
width = 0.30

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#e9d758'  # Red
color_prec ='#297373'  # Blue
color_acc = '#FACF5A'   # Orange
color_f1 = '#FF5959'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Accuracy')


plt.minorticks_on()

plt.xlabel("Approaches", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(80, 103)
plt.yticks(np.linspace(80, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 0.5, ['DNN',
'CNN',
'RNN',
'LSTM',
'BiLSTM',
'DNN \n+ LSTM',
'Proposed',

], fontsize=22, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
#for rect, p in zip(rects3, poi_Percentages):
   # height = rect.get_height()
   # ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
       #     rotation=90, color='black', fontweight='bold')
#for rect, p in zip(rects4, timo_Percentages):
    #height = rect.get_height()
    #ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
           # rotation=90, color='black', fontweight='bold')


ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()
############################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
Paid = [97.15,
96.67 ,
93.58 ,
99.07,

]
Unpaid = [95.78,
95.08,
90.89,
99,

]
poi =[ 96.13,
95.28 ,
90.52,
99.03,
]
timo = [95.90,
95.18,
90.70,
99.02,


poi_Percentages = [ 96.13,
95.28 ,
90.52,
99.03,
]
timo_Percentages = [95.90,
95.18,
90.70,
99.02,

]

n = 4
r = np.arange(n)
width = 0.15

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#8cb369'  # Red
color_prec ='#4F9DA6'  # Blue
color_acc = '#FACF5A'   # Orange
color_f1 = '#FF5959'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2.5, edgecolor='k', label='Accuracy')
rects2 = ax.bar(r + width, Unpaid, color=color_prec, width=width, linewidth=2.5, edgecolor='k', label='Precision')
rects3 = ax.bar(r + width * 2, poi, color=color_acc, width=width, linewidth=2.5, edgecolor='k', label='Recall')
rects4 = ax.bar(r + width * 3, timo, color=color_f1, width=width, linewidth=2.5, edgecolor='k', label='F1-Score')

plt.minorticks_on()

plt.xlabel("Methods", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(80, 103)
plt.yticks(np.linspace(80, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 1.5, ['RF' ,
'LightGBM' ,
'AdaBoost' ,
'Proposed',
], fontsize=22, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects4, timo_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')

ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()

#####################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

Paid = [95.83,
92.77,
97.89,
99.08,]
Unpaid = [93.82,
90 ,
97.20,
98.98,
]
poi =[ 94.81,
91.36,
97.54 ,
99.05,

]
timo = [95.90,
95.18,
90.70,
99.02,

]

Paid_Percentages = [95.83,
92.77,
97.89,
99.08,
]

timo_Percentages = [94.85,
91.45,
97.45,
99.03,

]

n = 4
r = np.arange(n)
width = 0.15

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#5f0f40'  # Red
color_prec ='#9a031e'  # Blue
color_acc =  '#0f4c5c'  # Orange
color_f1 = '#e36414'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Accuracy')

plt.xlabel("Methods", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(80, 103)
plt.yticks(np.linspace(80, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 1.5, ['Sparse AE-DNN' ,
'AE-DNN',
'VAE-DNN' ,
'Proposed',

], fontsize=21, rotation=0,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects3, poi_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects4, timo_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')

ax.spines['bottom'].set_color('black')

ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()

############################################
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
Paid = [90.16,
87.77,
92.29,
93.95,
97.10,
95.05,
99.12,
]
Unpaid = [85.65,
84.40,
87.85,
88.64,
92.27,
93.32,
99.04,
]

Unpaid_Percentages = [85.65,
84.40,
87.85,
88.64,
92.27,
93.32,
99.04,
]
#poi_Percentages = [ 96.13,95.28 ,90.52,99.03,]
#timo_Percentages = [95.90,95.18,90.70,99.02,]

n = 7
r = np.arange(n)
width = 0.30

fig, ax = plt.subplots(figsize=(12, 9))

# Define new distinct colors (Color Universal Design - CUD)
color_rec =  '#2a9d8f'  # Red
color_prec ='#e76f51'  # Blue
color_acc = '#FACF5A'   # Orange
color_f1 = '#FF5959'    # Light blue


rects1 = ax.bar(r, Paid, color=color_rec, width=width, linewidth=2, edgecolor='k', label='Accuracy')


plt.minorticks_on()

plt.xlabel("Methods", fontweight='bold', fontsize=24, labelpad=16)
plt.ylabel('Performance(%)', fontweight='bold', fontsize=22)
plt.ylim(80, 103)
plt.yticks(np.linspace(80, 100, 6), fontsize=22, fontweight='bold')
plt.xticks(r + width * 0.5, ['Character\nCNN',
'LSTM',
'CNN-LSTM',
'URLNet',
'Texception \nNet',
'GA',
'Proposed',], fontsize=22, rotation=40,
           fontweight='bold')

plt.legend(loc="lower right", fontsize=20, fancybox=True, framealpha=1, shadow=True, borderpad=1, facecolor='w')

for rect, p in zip(rects1, Paid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 0.5, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
for rect, p in zip(rects2, Unpaid_Percentages):
    height = rect.get_height()
    ax.text(rect.get_x() + rect.get_width() / 2, height + 0.5, str(p), ha='center', va='bottom', fontsize=16,
            rotation=90, color='black', fontweight='bold')
#for rect, p in zip(rects3, poi_Percentages):
   # height = rect.get_height()
   # ax.text(rect.get_x() + rect.get_width() / 2, height + 1, str(p), ha='center', va='bottom', fontsize=16,
       #     rotation=90, color='black', fontweight='bold')
#for rect, p in zip(rects4, timo_Percentages):
    #height = rect.get_height()
    #ax.text(rect.get_x() + rect.get_width() / 1.5, height + 1, str(p), ha='center', va='bottom', fontsize=16,
           # rotation=90, color='black', fontweight='bold')

ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
ax.set(facecolor="w")
plt.show()
################################################
import numpy as np
import matplotlib.pyplot as plt
# Define the data
categories =  ['DT' ,
'GAN' ,
'TWSVM' ,
'Optimized GA' ,
'RF' ,
'Proposed' ,

]
values1 = [0.23,
0.25,
0.17,
0.19,
0.21,
0.11,

]
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
# Close the plot by appending the start value
values1 += values1[:1]
#values2 += values2[:1]
angles += angles[:1]
# Create the radar chart
fig, ax = plt.subplots(figsize=(7, 7), subplot_kw={'polar': True})
# Plot the data points
ax.plot(angles, values1, marker='p', markerfacecolor='#ffcc00', markersize=15, color='#4b116f', label='Computation Time')  # Show data points as red markers
# Add text annotations for the coordinates
for angle, value in zip(angles, values1):
    ax.text(angle, value, f'({value})', ha='center', va='bottom', fontweight='bold')
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, fontweight='bold')
# Remove the radial axis numbers
ax.set_yticklabels([])
# Set the maximum value for the radial axis
ax.set_ylim(0, max(0, 0.3))
# Add a legend
ax.legend(loc='upper left',fontsize=15,bbox_to_anchor=(0.6, 1.1))
plt.show()
##############################################

import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x1 = [1.23398,
9.3521,
13.83318,
17.57107,
18.62717,
23.54339,
27.04476,
0.99485,
0.997,
0.99145,
0.99013,
0.99861,

]
# first plot with X and Y data
x=[3.90417,
7.96415,
12.02107,
21.3713,
32.22501,
38.40512,
48.08355,
67.20695,
81.03398,
88.10395,
95.45323,
101.31431,
108.97039,
112.51455,
115.75495,
121.91062,
131.92336,
142.23679,
150.78273,
156.3584,
165.80643,
171.12418,
179.34498,
187.00107,
198.50505,


]
y=[0.70731,
0.731,
0.76676,
0.79889,
0.83032,
0.83465,
0.84397,
0.85111,
0.89396,
0.92416,
0.93474,
0.95566,
0.95795,
0.95183,
0.95192,
0.97284,
0.9752,
0.97342,
0.97159,
0.98627,
0.97202,
0.9618,
0.98071,
0.983,
0.99295,

]

# second plt with x1 and y1 data
plt.plot(x,y,color='#008080',linestyle='solid',label='Training Accuracy',linewidth='2.5')
plt.plot(x1,y1,color='#cc9900',linestyle='solid',label='Testing Accuracy',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.1,1.05)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.1,1,10),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Accuracy",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="lower right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()
############################################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [0.15412098760788,
3.13059935044176,
8.25246002046994,
11.8979645563635,
15.3367440960851,
17.0701888231928,
22.0064069329192,
26.0694608236871,
36.5275202617574,
37.6964242061178,
40.5952591382742,
41.4625671250466,
44.6711967398516,
47.283661918104,
49.3187026027997,
53.3969826972516,
60.9515222174166,
62.9771929306143,
69.9566504500971,
89.1533795563769,
101.081938896395,
113.0163544686,
120.278668002675,
124.934372590684,
142.394143230544,
153.742935584132,
163.642310471641,
170.646364166306,
178.780670672902,
186.914977179498,
193.031811697958,
199.146303723542,
200.019467942501,


]
y =[1.0976861167002,
0.993058350100603,
0.791851106639838,
0.554426559356136,
0.461871227364184,
0.4397384305835,
0.419617706237424,
0.399496981891347,
0.365291750503018,
0.373340040241448,
0.353219315895372,
0.343158953722333,
0.355231388329979,
0.343158953722333,
0.339134808853118,
0.345171026156941,
0.323038229376257,
0.302917505030181,
0.292857142857142,
0.270724346076458,
0.262676056338027,
0.264688128772635,
0.240543259557344,
0.238531187122736,
0.232494969818913,
0.228470824949698,
0.23450704225352,
0.266700201207243,
0.240543259557344,
0.214386317907444,
0.222434607645874,
0.22645875251509,
0.22645875251509,

]
# first plot with X and Y data
x1=[0.09966,
5.44791,
8.63546,
11.52258,
16.45528,
20.22963,
25.16819,
26.90749,
33.30601,
37.08855,
41.73488,
46.09719,
53.36067,
62.08997,
68.77955,
82.17626,
89.15924,
95.26553,
99.0469,
105.73999,
108.64702,
115.92924,
124.34406,
131.61809,
141.22173,
146.75411,
147.62844,
158.3963,
160.72474,
165.97895,
170.05606,
174.41485,
185.46673,
193.03415,
200.06973,

]
y1=[0.50412,
0.47394,
0.4498,
0.40956,
0.3834,
0.3673,
0.35121,
0.33913,
0.33109,
0.32907,
0.31097,
0.30493,
0.2828,
0.27877,
0.27072,
0.28481,
0.28078,
0.27072,
0.2667,
0.26469,
0.25865,
0.26871,
0.22445,
0.22042,
0.21841,
0.22243,
0.22445,
0.22243,
0.22243,
0.24859,
0.25262,
0.24054,
0.22646,
0.22646,
0.24859,


]

# second plt with x1 and y1 data
plt.plot(x,y,color='#008080',linestyle='solid',label='Training Accuracy',linewidth='2.5')
plt.plot(x1,y1,color='#cc9900',linestyle='solid',label='Testing Accuracy',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.15,1.15)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.3,1.1,5),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Loss",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="upper right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()

###################################################


import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x1 = [1.75943,
6.33515,
11.21007,
16.72898,
21.01893,
32.69002,
55.13462,
85.59026,
109.28595,
147.75599,
178.22706,
197.9273,

]
y1 =[0.20654,
0.34593,
0.51364,
0.58983,
0.65733,
0.75307,
0.8596,
0.92862,
0.95196,
0.97258,
0.98149,
0.9909,

]
# first plot with X and Y data
x=[0.8296,
3.59616,
6.62831,
9.72888,
13.65658,
15.51411,
20.40043,
22.26265,
24.70245,
26.30104,
29.32983,
31.51606,
35.46591,
37.952,
42.8296,
46.84317,
51.14587,
53.3113,
56.06371,
58.85168,
61.90731,
64.37394,
67.13575,
68.99529,
71.75105,
75.75724,
77.59867,
80.07269,
83.44427,
84.68665,
87.74965,
90.53292,
93.90988,
99.15174,
103.44706,
108.67751,
110.53571,
112.36908,
117.29028,
120.38482,
123.44782,
128.07789,
130.22052,
132.07737,
135.14775,
137.31386,
139.4585,
142.23708,
144.69298,
148.6985,
152.07814,
155.47253,
158.84882,
161.93866,
166.5439,
169.31979,
173.93375,
176.70897,
181.01569,
186.55808,
190.25569,
193.63868,
199.49033,


]
y=[0.16884,
0.2138,
0.25386,
0.30411,
0.50808,
0.51538,
0.62605,
0.5581,
0.62433,
0.50259,
0.60596,
0.56572,
0.73779,
0.6637,
0.78269,
0.78779,
0.81389,
0.78119,
0.80216,
0.78767,
0.86389,
0.85297,
0.88345,
0.84421,
0.89429,
0.88336,
0.90295,
0.86807,
0.91814,
0.88327,
0.93553,
0.89629,
0.92893,
0.90491,
0.93698,
0.948,
0.92312,
0.93886,
0.94624,
0.9361,
0.95835,
0.94127,
0.94264,
0.95212,
0.95041,
0.95553,
0.95037,
0.95638,
0.90032,
0.95156,
0.9155,
0.9515,
0.96632,
0.96143,
0.97496,
0.97968,
0.96489,
0.95179,
0.98481,
0.98476,
0.96601,
0.97905,
0.99463,

]

# second plt with x1 and y1 data
plt.plot(x,y,color='#cc6600',linestyle='solid',label='Training Loss',linewidth='2.5')
plt.plot(x1,y1,color='#006699',linestyle='solid',label='Testing Loss',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.1,1.05)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.1,1,10),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Accuracy",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="lower right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()



#######################################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [2.69265,
2.7347,
2.79778,
5.00805,
4.46271,
4.51922,
6.13947,
13.22497,
20.61665,
29.52215,
39.94277,
54.95478,
91.39411,
197.03271,


]
y =[0.96695,
0.90515,
0.81245,
0.71395,
0.61545,
0.5324,
0.40107,
0.33734,
0.27361,
0.23498,
0.21953,
0.20601,
0.20021,
0.19056,

]
# first plot with X and Y data
x1=[1.92523,
11.00287,
10.55083,
13.10145,
19.89128,
26.65746,
30.30402,
31.61678,
34.95848,
38.01108,
38.98481,
39.90992,
43.86398,
46.6485,
48.47638,
51.23989,
53.3884,
54.60261,
57.98372,
64.11389,
75.43991,
87.38093,
89.84219,
95.65698,
99.95401,
104.85026,
112.20908,
122.3209,
144.05704,
149.87708,
156.30948,
163.6486,
183.24673,
197.64112,

]
y1=[0.74485,
0.90322,
0.6676,
0.51888,
0.4397,
0.39528,
0.43584,
0.30644,
0.34506,
0.35858,
0.27747,
0.26781,
0.30644,
0.26395,
0.27747,
0.26588,
0.25815,
0.27361,
0.25429,
0.24464,
0.2485,
0.2485,
0.23112,
0.23498,
0.21953,
0.22339,
0.20794,
0.19635,
0.20021,
0.19635,
0.19249,
0.20601,
0.20215,
0.19635,

]

# second plt with x1 and y1 data
plt.plot(x1,y1,color='#cc6600',linestyle='solid',label='Training Loss',linewidth='2.5')
plt.plot(x,y,color='#006699',linestyle='solid',label='Testing Loss',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.15,1.15)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.3,1.1,5),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Loss",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="upper right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()
#################################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [0.36963,
0.36963,
1.93123,
1.93123,
6.61605,
19.73352,
39.40974,
58.77364,
65.95702,
69.08023,
73.76504,
84.69628,
97.81375,
125.61032,
143.10029,
149.97135,
153.7192,
160.27794,
171.52149,
200.13181,

]
y =[0.20042,
0.34908,
0.54661,
0.67081,
0.75529,
0.81306,
0.85926,
0.8923,
0.93328,
0.93561,
0.93859,
0.93623,
0.96884,
0.97022,
0.97947,
0.98482,
0.98465,
0.98437,
0.98765,
0.99595,


]
# first plot with X and Y data
x1=[0.36963,

40.3467,
46.90544,
50.02865,
53.15186,
55.02579,
60.64756,
62.52149,
68.14327,
69.39255,
74.70201,
83.75931,
88.44413,
90.94269,
93.44126,
96.25215,
104.99713,
114.05444,
116.24069,
119.67622,
125.92264,
128.4212,
130.91977,
138.41547,
140.91404,
147.7851,
154.03152,
157.15473,
160.27794,
163.71347,
169.33524,
173.70774,
176.51862,
179.32951,
182.76504,
185.88825,
191.19771,
194.32092,
200.31805,



]
y1=[0.40287,
0.7065,
0.72907,
0.77044,
0.77783,
0.80035,
0.79078,
0.82265,
0.81496,
0.8318,
0.82973,
0.83891,
0.87262,
0.84416,
0.86834,
0.87386,
0.86996,
0.88117,
0.86587,
0.88273,
0.87496,
0.88996,
0.88032,
0.88745,
0.87032,
0.89467,
0.8908,
0.89821,
0.89971,
0.89932,
0.91793,
0.90908,
0.93633,
0.91929,
0.93047,
0.93203,
0.93569,
0.93539,
0.95453,
0.9544,
0.96297,
0.97411,
0.97387,
0.96992,
0.94485,
0.97908,
0.97894,
0.98197,
0.98422,
0.99537,
0.99516,

]

# second plt with x1 and y1 data
plt.plot(x,y,color='#00802b',linestyle='solid',label='Training Loss',linewidth='2.5')
plt.plot(x1,y1,color='#7209b7',linestyle='solid',label='Testing Loss',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.1,1.05)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.1,1,10),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Accuracy",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="lower right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()
###############################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [1.10848,
1.15033,
3.28821,
8.67538,
18.49708,
23.83748,
34.79643,
44.5726,
57.60174,
66.18158,
72.09307,
76.2396,
80.6729,
87.17394,
96.95256,
100.79509,
112.61806,
120.90251,
129.77527,
135.97107,
145.442,
160.49949,
167.00421,
181.78231,
193.3062,
198.92229,



]
y =[1.04189,
0.97106,
0.85235,
0.73371,
0.60889,
0.56941,
0.51962,
0.47189,
0.41797,
0.39522,
0.38908,
0.37041,
0.36633,
0.36229,
0.31039,
0.3063,
0.29403,
0.27127,
0.25269,
0.2653,
0.23424,
0.24702,
0.23673,
0.22243,
0.2164,
0.21026,

]
# first plot with X and Y data
x1=[-0.3057,
3.9196,
6.91781,
11.06557,
11.3745,
12.86006,
15.2281,
15.83242,
17.91369,
20.5845,
22.07006,
22.95746,
24.75073,
28.00001,
30.95883,
32.44686,
35.10536,
38.66604,
40.43468,
42.51841,
47.2508,
49.32714,
53.46383,
58.19498,
61.74828,
65.30034,
67.95884,
72.10414,
76.53745,
79.49627,
83.34126,
86.89085,
90.13029,
92.80357,
96.05778,
103.74652,
109.94971,
115.56211,
120.88651,
124.72657,
128.56664,
131.53161,
135.66707,
140.09545,
145.12815,
152.21873,
160.49579,
162.56352,
170.53658,
175.56066,
178.81118,
183.8365,
189.1572,
194.47668,
198.02258,


]
y1=[0.93562,
0.78361,
0.70867,
0.68792,
0.66501,
0.65045,
0.64216,
0.61926,
0.59638,
0.5756,
0.56104,
0.55898,
0.5236,
0.52366,
0.51538,
0.49666,
0.49671,
0.46969,
0.47598,
0.44894,
0.43861,
0.42407,
0.42206,
0.41382,
0.3993,
0.38687,
0.38692,
0.37033,
0.36625,
0.35798,
0.34972,
0.34145,
0.35818,
0.33323,
0.32496,
0.31052,
0.31064,
0.31075,
0.29835,
0.29842,
0.2985,
0.2798,
0.27988,
0.28413,
0.26548,
0.26353,
0.25327,
0.25331,
0.25763,
0.25356,
0.25154,
0.24539,
0.23924,
0.23517,
0.23316,



]

# second plt with x1 and y1 data
plt.plot(x,y,color='#00802b',linestyle='solid',label='Training Loss',linewidth='2.5')
plt.plot(x1,y1,color='#7209b7',linestyle='solid',label='Testing Loss',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.15,1.15)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.3,1.1,5),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Loss",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="upper right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()
###########################################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [0.87395,
3.01489,
3.82531,
4.37618,
6.78164,
8.39603,
9.99901,
11.60993,
12.96377,
15.64367,
18.86154,
22.87246,
24.72655,
27.13548,
30.07295,
32.73201,
35.67742,
38.87395,
42.08238,
43.94342,
46.3469,
49.27246,
52.48089,
54.60298,
57.00893,
58.34591,
60.74342,
63.41439,
66.07444,
69.5469,
74.8665,
78.61241,
81.00099,
83.14045,
86.06898,
88.47395,
89.79851,
93.00893,

180.46303,
187.39653,
191.65658,
195.12556,
200.98908,




]
y =[0.1972,
0.22563,
0.26043,
0.3174,
0.33949,
0.38851,
0.40112,
0.43907,
0.50709,
0.5545,
0.61772,
0.66034,
0.62388,
0.65705,
0.67596,
0.65689,
0.70112,
0.69628,
0.72943,
0.71513,
0.73089,
0.71181,
0.74496,
0.71324,
0.73691,
0.75112,
0.74788,
0.7668,
0.75089,
0.77612,
0.74272,
0.7901,
0.75837,
0.78205,
0.77247,
0.79298,
0.76761,
0.80709,
0.81966,
0.80537,
0.84006,
0.84774,
0.86184,
0.84275,
0.88531,
0.87092,
0.89291,
0.8927,
0.88314,
0.90994,
0.91299,
0.92865,
0.93742,
0.95511,
0.96286,
0.96491,
0.97751,
0.97156,
0.987877,
0.98292,
0.99433,


]
# first plot with X and Y data
x1=[0.60744,
3.27742,
5.42581,
6.50273,
9.44615,
12.65955,
15.34888,
16.16328,
19.65112,
23.39206,
34.33598,
46.60993,
56.48784,
63.42382,
77.82333,
81.28834,
83.95831,
89.2928,
96.22184,
98.89231,
100.49479,
101.83027,
107.96278,
116.75931,
123.15633,
128.48933,
134.89032,
139.42035,
144.22184,
155.68288,
160.4804,
166.34243,
171.67593,
182.87097,
186.0665,
188.1995,
190.8665,
195.93052,
200.59553,



]
y1=[0.19721,
0.21296,
0.26513,
0.29992,
0.33783,
0.3868,
0.46428,
0.51175,
0.58604,
0.61759,
0.67267,
0.7198,
0.77491,
0.76687,
0.82336,
0.82485,
0.8606,
0.85469,
0.85449,
0.87182,
0.85285,
0.87231,
0.89163,
0.89771,
0.90069,
0.92003,
0.91567,
0.91396,
0.92806,
0.94248,
0.94392,
0.94059,
0.98151,
0.98752,
0.98951,
0.98262,
0.99887,
0.99931,
0.99923,


]

# second plt with x1 and y1 data
plt.plot(x,y,color='#ef745c',linestyle='solid',label='Training',linewidth='2.5')
plt.plot(x1,y1,color='#34073d',linestyle='solid',label='Testing',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.1,1.05)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.1,1,10),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Accuracy",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="lower right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()
######################################
import matplotlib.pyplot as plt
import numpy as np
fig,ax = plt.subplots(figsize =(12,8))
x = [1.0004,
3.15398,
4.27953,
5.81672,
7.42076,
9.38908,
15.73632,
20.06509,
27.11579,
34.17764,
43.57765,
44.92608,
49.65813,
56.6949,

196.61687,
198.63533,

]
y =[0.9902,
0.63054,
0.48331,

0.23688,
0.20229,
0.22032,
0.2164,
0.19627,
0.21101,
0.19597,
0.1959,
0.20126,
0.19368,
0.19547,
0.20282,
0.19154,
0.19145,
0.1913,
0.19493,
0.1949,


]
# first plot with X and Y data
x1=[0.28996,
4.72112,
10.64558,
17.04017,
22.40325,
27.11579,
32.50394,
36.84664,
43.21895,
49.31614,
50.66179,
61.72435,
69.46181,
78.54491,
85.28706,
89.66041,
99.05484,
110.49282,
123.27645,
128.33655,
135.06477,
145.14039,
153.22261,
157.27069,
161.63846,
164.68288,
168.36111,
174.0801,
177.46372,
188.543,
197.6261,


]
y1=[0.51506,
0.32865,
0.24097,
0.24272,
0.22959,
0.23137,
0.235,
0.21443,
0.20128,
0.22913,
0.2291,
0.20283,
0.2027,
0.20254,
0.21174,
0.21167,
0.19474,
0.19454,
0.19432,
0.20355,
0.20344,
0.19209,
0.19754,
0.20492,
0.20112,
0.21225,
0.19728,
0.19718,
0.21017,
0.19507,
0.19491,

]

# second plt with x1 and y1 data
plt.plot(x,y,color='#ef745c',linestyle='solid',label='Training',linewidth='2.5')
plt.plot(x1,y1,color='#34073d',linestyle='solid',label='Testing',linewidth='2.5')
plt.minorticks_on()
plt.xlim(-9,209)
plt.ylim(0.15,1.15)
plt.xticks(np.linspace(0,200,11),fontweight ='bold', fontsize = 17)
plt.yticks(np.linspace(0.3,1.1,5),fontweight ='bold', fontsize = 17)
plt.xlabel("Epochs",fontweight ='bold', fontsize = 22,labelpad=11)
plt.ylabel("Loss",fontweight ='bold', fontsize = 22,labelpad=11)
ax.set_facecolor("white")	
ax.spines['bottom'].set_color('black')
ax.spines['bottom'].set_linewidth(2)
ax.spines['top'].set_color('black')
ax.spines['top'].set_linewidth(2)
ax.spines['right'].set_color('black')
ax.spines['right'].set_linewidth(2)
ax.spines['left'].set_color('black')
ax.spines['left'].set_linewidth(2)
fontsize = 20
plt.legend(loc="upper right", frameon=True, fontsize=fontsize,facecolor='w')
plt.show()



