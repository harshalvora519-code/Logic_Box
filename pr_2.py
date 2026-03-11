print("\nWelcome to the pattern generator and number analyzer")

while True:
       print("\n=======================")
       print("Select an option:")
       print("1. Generate a pattern")
       print("2. Analyze a range of numbers")
       print("3. Exit")

       choice = int(input("Enter your choice : "))

       match choice:
              case 1:
                     print("Pattern generator")
                     n = int(input("Enter the num of rows for the pattern: "))
                     for i in range(1,n+1):
                            for j in range(i):
                                   print("*",end='')
                            print()

              case 2:
                     print("Number analyzer")
                     start = int(input("\nEnter the start of the range :"))
                     end = int(input("Enter the end of the range :"))

                     total_sum = 0

                     for num in range(start, end+1):
                            if num < 0:
                                   continue
                            elif num % 2 == 0:
                                   print(f"Number {num} is Even")
                            else:
                                   print(f"Number {num} is Odd")

                            total_sum += num
                     print(f"Sum of all numbers from {start} to {end} is: {total_sum}")
                
              case 3:
                     print("Exiting the program. Goodbye!")
                     break
                     