import pandas as pd


def load_student_data(grade, student_name):

    main_file = f"grades/{grade}.xlsx"
    copy_file = f"grades/{grade}_copy.xlsx"

    df_main = pd.read_excel(main_file)
    df_copy = pd.read_excel(copy_file)

    df_main.columns = df_main.columns.str.strip()
    df_copy.columns = df_copy.columns.str.strip()

    student_main = df_main[df_main["Student Name"] == student_name].iloc[0]
    student_copy = df_copy[df_copy["Student Name"] == student_name].iloc[0]

    data = {}

    data.update(student_main.to_dict())
    data.update(student_copy.to_dict())

    print(data.keys())
    return data