import pandas as pd

def save_to_excel(data, file_name):
    df = pd.DataFrame(data)

    grouped = (
        df.groupby("airline", as_index=False)
        .min("price")
        .sort_values(by="price")
    )

    with pd.ExcelWriter(file_name, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Raw_Data", index=False)
        grouped.to_excel(writer, sheet_name="Grouped_By_Airline", index=False)
