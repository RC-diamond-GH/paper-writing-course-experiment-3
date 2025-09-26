import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.font_manager import FontProperties

# MacOS
font_path = r'/System/Library/Fonts/STHeiti Medium.ttc'

class TemperatureAnimator:
    def __init__(self, csv_path):
        try:
            # 读取数据，并将第一列作为日期索引
            self.df = pd.read_csv(csv_path, index_col=0, parse_dates=True)
            self.cities = self.df.columns
            self.dates = self.df.index
            
            # 解决matplotlib中文显示问题
            # 请确保你的系统中有这个字体，或者换成你有的任何中文字体
            self.font = FontProperties(fname=font_path, size=12) 
            print("数据加载成功！")

        except FileNotFoundError:
            print(f"错误: 文件 '{csv_path}' 未找到。")
            self.df = None
        except Exception as e:
            print(f"加载数据时发生错误: {e}")
            self.df = None

    def _get_consistent_colors(self):
        cmap = plt.get_cmap('tab10')
        return {city: cmap(i) for i, city in enumerate(self.cities)}

    def create_animated_line_chart(self, output_filename="temperature_lines.gif", fps=15):
        if self.df is None:
            print("数据未加载，无法创建动画。")
            return

        fig, ax = plt.subplots(figsize=(12, 7))
        colors = self._get_consistent_colors()
        lines = {city: ax.plot([], [], label=city, color=colors[city])[0] for city in self.cities}
        
        # 初始化图表
        ax.set_xlim(self.dates.min(), self.dates.max())
        ax.set_ylim(self.df.min().min() - 5, self.df.max().max() + 5)
        ax.set_title("城市每日平均温度变化", fontproperties=self.font)
        ax.set_xlabel("日期", fontproperties=self.font)
        ax.set_ylabel("平均温度 (°C)", fontproperties=self.font)
        ax.legend(prop=self.font)
        ax.grid(True)
        fig.autofmt_xdate() # 自动格式化X轴的日期标签

        # 动态更新函数
        def update(frame):
            date_up_to = self.dates[frame]
            for city in self.cities:
                lines[city].set_data(self.dates[:frame+1], self.df[city][:frame+1])
            
            # 更新标题以显示当前日期
            ax.set_title(f"城市每日平均温度变化 ({date_up_to.strftime('%Y-%m-%d')})", fontproperties=self.font)
            return list(lines.values())

        # 创建动画
        ani = animation.FuncAnimation(fig, update, frames=len(self.dates), blit=True)
        
        print(f"正在生成动态折线图: {output_filename}...")
        ani.save(output_filename, writer='pillow', fps=fps)
        print("动态折线图生成完毕！")
        plt.close(fig)


    def create_animated_bar_race(self, output_filename="temperature_bar_race.gif", fps=10):
        if self.df is None:
            print("数据未加载，无法创建动画。")
            return

        fig, ax = plt.subplots(figsize=(10, 8))
        colors = self._get_consistent_colors()

        # 动态更新函数
        def update(frame):
            ax.clear()
            current_date = self.dates[frame]
            current_data = self.df.iloc[frame].sort_values(ascending=False)
            
            # 绘制条形图
            bars = ax.barh(current_data.index, current_data.values, color=[colors[city] for city in current_data.index])
            
            # 设置图表样式
            ax.set_title(f"各城市温度排名 ({current_date.strftime('%Y-%m-%d')})", fontproperties=self.font)
            ax.set_xlabel("平均温度 (°C)", fontproperties=self.font)
            ax.set_xlim(self.df.min().min() - 5, self.df.max().max() + 5)
            
            # 设置Y轴标签字体
            ax.tick_params(axis='y', labelsize=12)
            for label in ax.get_yticklabels():
                label.set_fontproperties(self.font)

            # 在条形图上显示温度值
            for bar in bars:
                width = bar.get_width()
                ax.text(width + 0.5, bar.get_y() + bar.get_height()/2, f'{width:.1f}', 
                        va='center', ha='left', fontsize=10)

            plt.tight_layout()

        # 创建动画
        ani = animation.FuncAnimation(fig, update, frames=len(self.dates))
        
        print(f"正在生成动态条形排序图: {output_filename}...")
        ani.save(output_filename, writer='pillow', fps=fps)
        print("动态条形排序图生成完毕！")
        plt.close(fig)
