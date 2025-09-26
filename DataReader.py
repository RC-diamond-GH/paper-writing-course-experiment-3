import pandas as pd

data_column_name = '日期'

def read_data(file_path):
    df = pd.read_csv(file_path)

    # 将第一列 '日期' 转换为 datetime 对象
    df[data_column_name] = pd.to_datetime(df[data_column_name])

    # 将第一列 '日期' 设置为索引
    df.set_index(data_column_name, inplace=True)

    # 确保数据按日期排序
    df.sort_index(inplace=True)

    return df
