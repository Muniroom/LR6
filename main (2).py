from purchase_analyzer import read_purchases, count_errors, write_report

def main():
    input_file = 'purchases.txt'
    output_file = 'report.txt'

    purchases = read_purchases(input_file)
    errors = count_errors(input_file)
    write_report(purchases, errors, output_file)
    print(f"Report saved to {output_file}")

if __name__ == '__main__':
    main()