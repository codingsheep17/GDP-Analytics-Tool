import numpy as np
import matplotlib.pyplot as plt

class GdpAnalysis:
    
    def main(self):
        # EXTRACTING ALL OF THE GDP VALUES
        try:
            np.set_printoptions(suppress=True, formatter={'float_kind':'{:,.2f}'.format})
            # GDP values (all years 2020–2025)
            self.arr_values = np.genfromtxt(
                        "GDP.csv",
                        delimiter=",",
                        skip_header=1,
                        usecols=(1, 2, 3, 4, 5, 6),  
                        filling_values=0.0   # replace missing values with NaN
                    )     
        except Exception as e:
            print(f"Error While Loading Values File {e}")
        
        #EXTRACTING ALL OF THE GDP COUNTRIES
        try:
            # Country names
            self.arr_countries = np.genfromtxt(
                            "GDP.csv",
                            delimiter=",",
                            skip_header=1,
                            usecols=0,    # Country column
                            dtype=str
                        )
        except Exception as f:
            print(f"Error {f}")
        self.user_menu()    
            
    def user_menu(self):
        running = True
        while running:    
            try:
                self.user_main_menu_choice = int(input("""==== MAIN MENU ====
1: View GDP
2: Statistical Analysis
3: Growth Analysis
4: Visualizaiton
5: Exit
Enter Your Choice (1-5) -> """))
                if self.user_main_menu_choice == 1:
                    self.view_gdp()
                elif self.user_main_menu_choice == 2:
                    self.statistical_analysis()
                elif self.user_main_menu_choice == 3:
                    self.growth_analysis()
                elif self.user_main_menu_choice == 4:
                    self.visualization()
                elif self.user_main_menu_choice == 5:
                    print("Thanks For Using!!")
                    running = False   
            except Exception as e:
                print(f"Error {e}")
    
    def view_gdp(self):
        try:   
            self.user_gdp_view_choice = int(input("""=== GDP MENU ===
    1: All Countries
    2: Specific Country
    Enter Your Choice (1-2) -> """))
                                            
            if self.user_gdp_view_choice == 1:
                self.show_all_gdp()
            elif self.user_gdp_view_choice == 2:
                self.country_name_to_search = str(input("Enter The Name Of The Country --> "))
                self.show_specific_gdp()
        except Exception as e:
            print(f"Error {e}")
        
    def show_all_gdp(self):
        j = 0
        for i in self.arr_countries:
            print(f"\t=== GDP OF {i} ===\n2020\t2021\t2022\t2023\t2024\t2025\n{self.arr_values[j][0]}|{self.arr_values[j][1]}|{self.arr_values[j][2]}|{self.arr_values[j][3]}|{self.arr_values[j][4]}|{self.arr_values[j][5]}\n")
            j+=1
    
    def show_specific_gdp(self):
        found = False
        for idx, country in enumerate(self.arr_countries):
            if country.lower() == self.country_name_to_search.lower():
                found = True
                print(idx)
                print(f"\t=== GDP OF {country} ===")
                print("2020\t2021\t2022\t2023\t2024\t2025")
                print(
                    f"{self.arr_values[idx][0]:.2f}\t"
                    f"{self.arr_values[idx][1]:.2f}\t"
                    f"{self.arr_values[idx][2]:.2f}\t"
                    f"{self.arr_values[idx][3]:.2f}\t"
                    f"{self.arr_values[idx][4]:.2f}\t"
                    f"{self.arr_values[idx][5]:.2f}"
                )
                break
        if not found:
            print("❌ Country not found!")
    
    def statistical_analysis(self):
        self.running = True 
        while self.running:
            self.stats_country = str(input("Enter The Name Of The Country: "))
            for idx, country in enumerate(self.arr_countries):
                if not country.lower() == self.stats_country.lower():
                    status = "Country Not Found"
                else:
                    status = country
                    idx_no = idx
                    break
            if status:
                self.country_to_cal_stats = status
                print(f"Status --> {self.country_to_cal_stats}")
            else:
                print(f"Status is {status}") 
                
            self.user_stats_choice = int(input("""=== STATISTICAL ANALYSIS ===
        1: Average GDP of a Country
        2: Maximum GDP of a Country
        3: Minimum GDP of a Country
        4: Standard Deviation (STD)
        5: Return To Main Menu
        Enter Your Choice: """))
            stat_country_arr = self.arr_values[idx]
            if self.user_stats_choice == 1:
                print(f"Average GDP of {self.country_to_cal_stats} is {np.average(stat_country_arr):.2f}")
            elif self.user_stats_choice == 2:
                print(f"Maximum GDP of {self.country_to_cal_stats} is {np.max(stat_country_arr):.2f}")
            elif self.user_stats_choice == 3:
                print(f"Minimum GDP of {self.country_to_cal_stats} is {np.min(stat_country_arr):.2f}")
            elif self.user_stats_choice == 4:
                print(f"Standard deviation of {self.country_to_cal_stats} is {np.std(stat_country_arr):.2f}")
            elif self.user_stats_choice == 5:
                print("Returning To Main Menu")
                self.running = False
                
    def enter_country(self):
        self.stats_country = input("Enter The Name Of The Country: ").strip()
        self.idx_no = None  # initialize
        
        for idx, country in enumerate(self.arr_countries):
            if country.lower() == self.stats_country.lower():
                self.country_to_cal_stats = country
                self.idx_no = idx
                break
        
        if self.idx_no is not None:
            print(f"✅ Country Found: {self.country_to_cal_stats}")
            self.analysis_country_arr = self.arr_values[self.idx_no]
        else:
            print("❌ Country Not Found!")
    
    def growth_analysis(self):
        running = True
        while running:
            try:
                self.growth_analysis_choice = int(input("""=== GROWTH ANALYSIS ===
    1: Year-to-Year Growth Of a Country
    2: Average Growth Rate (CAGR) of Country
    3: World Growth Trend
    4: Return To Main Menu
    Enter Your Choice: """))
        
                
                if self.growth_analysis_choice == 1:
                    self.enter_country()
                    growth_rates = []                             # store all growth % here
                    years = [2020, 2021, 2022, 2023, 2024, 2025]  # year labels
                    for i in range(len(self.analysis_country_arr) - 1):
                        current = self.analysis_country_arr[i]
                        next_year = self.analysis_country_arr[i + 1]

                        # Avoid division by zero
                        if current == 0:
                            growth = 0
                        else:
                            growth = ((next_year - current) / current) * 100

                        growth_rates.append(growth)

                        print(f"Growth of {self.country_to_cal_stats} from {years[i]}–{years[i+1]} is {growth:.2f}%")
                    print(f"Best Growth Year {max(growth_rates):.2f}")
                    print(f"Worst Growth Year {min(growth_rates):.2f}")
                        
                elif self.growth_analysis_choice == 2:
                    self.enter_country()
                    cagr_country_val1 = self.analysis_country_arr[0]
                    if self.analysis_country_arr[-1] == 0:
                        cagr_country_val2 = self.analysis_country_arr[-2]
                        year = 4
                    else:
                        cagr_country_val2 = self.analysis_country_arr[-1]
                        year = 5
                    country_cagr = ((cagr_country_val2/cagr_country_val1)**(1/year) - 1) * 100
                    
                    print(f"CAGR of {self.stats_country} is {country_cagr:.2f}")
                    
                elif self.growth_analysis_choice == 3:
                    world_2020_gdp = np.sum(self.arr_values[:,0])
                    world_2021_gdp = np.sum(self.arr_values[:,1])
                    world_2022_gdp = np.sum(self.arr_values[:,2])
                    world_2023_gdp = np.sum(self.arr_values[:,3])
                    world_2024_gdp = np.sum(self.arr_values[:,4])
                    world_2025_gdp = np.sum(self.arr_values[:,5])
                    world_gdps = [world_2020_gdp, world_2021_gdp, world_2022_gdp, world_2023_gdp, world_2024_gdp, world_2025_gdp]
                    
                    self.world_growth_values = []
                    years = [2020, 2021, 2022, 2023, 2024, 2025] 
                    for i in range(len(world_gdps) - 1):
                        current_gdp = world_gdps[i]
                        next_gdp = world_gdps[i+1]
                        
                        world_growth = ((next_gdp - current_gdp)/current_gdp) * 100
                        self.world_growth_values.append(world_growth)
                        print(f"Growth of World from {years[i]}–{years[i+1]} is {world_growth:.2f}%")
                    print(f"Best Growth Year {max(self.world_growth_values):.2f}")
                    print(f"Worst Growth Year {min(self.world_growth_values):.2f}")
                          
                elif self.growth_analysis_choice == 4:
                    running = False
                    break
            except Exception as g:
                print(f"Error in Growth Anaylsis {g}")
    
    def visualization(self):
        pass
    
if __name__=="__main__":
    gdp_analysis = GdpAnalysis()
    gdp_analysis.main()