import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('pomodoro_history.csv')
print(df)

# Convertimos fechas (ignorando errores)
df['inicio'] = pd.to_datetime(df['Start'], errors='coerce')
df['fin'] = pd.to_datetime(df['End'], errors='coerce')
df['day'] = df['inicio'].dt.date
df['Category'] = df['Type'].map({
    'trabajo': 'Work',
    'descanso_corto': 'Short Break',
    'descanso_largo': 'Long Break'
})
summary = df.groupby(['day', 'Category'])['Duration (min)'].sum().unstack(fill_value=0)
summary.plot(kind='bar', stacked=True)
plt.title('Pomodoro Sessions Summary')
plt.xlabel('Date')
plt.ylabel('Total Minutes')
plt.legend(title='Category')
plt.tight_layout()
plt.show()