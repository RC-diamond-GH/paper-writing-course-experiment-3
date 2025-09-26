from Charts import TemperatureAnimator

if __name__ == "__main__":
    csv_file_path = "data.csv"
    animator = TemperatureAnimator(csv_file_path)
    if animator.df is not None:
        animator.create_animated_line_chart(output_filename="temperature_lines.gif", fps=30)
        animator.create_animated_bar_race(output_filename="temperature_bar_race.gif", fps=10)

