from counterpoint_series import Counterpoint_series

def main():
    name = input("input name for counterpoint series: ")
    counterpoint = Counterpoint_series(name)
    print("series 1: ", counterpoint.series1.get_notes())
    print("series 2: ", counterpoint.series2.get_notes())
    mobius = input("do you want to create a mobius strip? (y/n): ")
    if mobius.lower() == "y":
        counterpoint.mobius_strip()
        print("mobius strip created!")
        print("series 1: ", counterpoint.series1.get_notes())
        print("series 2: ", counterpoint.series2.get_notes())

main()