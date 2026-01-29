import pandas as pd
import argparse

def main():
    parser = argparse.ArgumentParser(description="CSV Reader")
    parser.add_argument("--file",type= str,required = True, help= "A CSV file")
    parser.add_argument("--hd",type= int , default = 0,help= "NO. of rows to preview")
    args=parser.parse_args()

    df= pd.read_csv(args.file)
    print(f"No. of rows : {df.shape[0]}")
    print(f"No. of columns : {df.shape[1]}")
    print("Columns are: ")

    for i in df.columns:
        print(i)

    if args.hd >0 :
        print(f"First {args.hd} rows are: ")
        print(df.head(args.hd))

if __name__ == "__main__":
    main()