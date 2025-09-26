from Charts import TemperatureAnimator

if __name__ == "__main__":
    # 1. 指定您的CSV文件路径
    csv_file_path = "data.csv"

    # 2. 实例化动画制作器
    animator = TemperatureAnimator(csv_file_path)

    # 3. 检查数据是否成功加载，然后调用方法生成动画
    if animator.df is not None:
        # 生成动态折线图 (速度较快)
        animator.create_animated_line_chart(output_filename="temperature_lines.gif", fps=30)
        
        # 生成动态条形排序图 (速度较慢)
        animator.create_animated_bar_race(output_filename="temperature_bar_race.gif", fps=10)

