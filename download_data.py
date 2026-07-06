import pandas as pd
import os

print("📥 Creating sample ISL dataset...")

if not os.path.exists('data'):
    os.makedirs('data')

data = {
    'video_name': ['train_1.mp4', 'train_2.mp4', 'status_1.mp4', 'status_2.mp4', 
                   'help_1.mp4', 'help_2.mp4', 'blood_1.mp4', 'hospital_1.mp4',
                   'hello_1.mp4', 'thankyou_1.mp4'],
    'label': ['train', 'train', 'status', 'status', 'help', 'help', 
              'blood', 'hospital', 'hello', 'thankyou']
}

df = pd.DataFrame(data)
df.to_csv('data/labels.csv', index=False)
print("✅ labels.csv created successfully!")
print(f"✅ Found {len(df['label'].unique())} signs: {df['label'].unique()}")