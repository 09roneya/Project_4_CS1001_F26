import sys
import build_data 
import hw3
import data
SUPPORTED_FIELDS = [
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level"
]
def parse_operations(string:str) -> list[str|float]:
    components = string.split(":")
    operation = components[0].strip()
    if operation == "display": 
        if len(components) != 1:
            raise ValueError
        return [operation]
    if operation =="filter-state": 
        if len(components) == 2 and components[1].strip() != "":
            state = components[1].strip()
            return [operation, state]
        raise ValueError
    if operation == "filter-gt" or operation == "filter-lt": 
        if len(components) !=3: 
            raise ValueError
        field = components[1].strip()
        if field not in SUPPORTED_FIELDS:
            raise ValueError
        num = float(components[2].strip())
        return [operation, field, num]
    if operation == "population-total":   
        if len(components) != 1: 
            raise ValueError 
        return [operation] 
    if operation == "population": 
        if len(components) != 2: 
            raise ValueError 
        field = components[1].strip()
        if field not in SUPPORTED_FIELDS:
            raise ValueError
        return [operation, field]
    if operation == "percent": 
        if len(components) != 2: 
            raise ValueError 
        field = components[1].strip()
        if field not in SUPPORTED_FIELDS:
            raise ValueError
        return [operation, field]
    raise ValueError

def display(counties: list[data.CountyDemographics] ) -> None:
    for i in counties: 
        print(f"County: {i.county} State: {i.state} Education: {i.education} Ethnicity: {i.ethnicities} Income: {i.income} Population: {i.population}")


def main () -> None: 

    if len(sys.argv) != 2:
        print("Error: expected exactly one operation-file argument")
        return
    filename = sys.argv[1]
    try:
        with open(filename, "r") as file: 
            current_counties = build_data.get_data()
            print (f"Initial entries: {len(current_counties)}")
            for line_number, line in enumerate(file, start=1):
                try: 
                    newline = line.strip()
                    if newline == "": 
                        continue
                    parsed = parse_operations(newline) 
                    if parsed[0]=="display": 
                        display(current_counties)
                    if parsed[0] == "filter-state": 
                        state = parsed[1]
                        filtered = hw3.filter_by_state(current_counties, state)
                        print (f"Filter: state == {state} ({len(filtered)} entries)")
                        current_counties = filtered
                    if parsed[0] == "filter-gt":
                        threshold = parsed[2]
                        field = parsed[1]
                        field_parts = field.split(".",1)
                        if field_parts[0] ==  "Education":
                            filtered = hw3.education_greater_than(current_counties, field_parts[1], threshold)
                        elif field_parts[0] ==  "Ethnicities":
                            filtered = hw3.ethnicity_greater_than(current_counties, field_parts[1], threshold)
                        else: 
                            filtered = hw3.below_poverty_level_greater_than(current_counties, threshold)
                        current_counties = filtered
                        print(f"Filter: {field} gt {threshold} ({len(current_counties)} entries)") 
                    if parsed[0] == "filter-lt":
                        threshold = parsed[2]
                        field = parsed[1]
                        field_parts = field.split(".",1)
                        if field_parts[0] ==  "Education":
                            filtered = hw3.education_less_than(current_counties, field_parts[1], threshold)
                        elif field_parts[0] ==  "Ethnicities":
                            filtered = hw3.ethnicity_less_than(current_counties, field_parts[1], threshold)
                        else: 
                            filtered = hw3.below_poverty_level_less_than(current_counties, threshold)
                        current_counties = filtered
                        print(f"Filter: {field} lt {threshold} ({len(current_counties)} entries)") 
                    if parsed[0] == "population-total": 
                        print(f"2014 population: {hw3.population_total(current_counties)}")
                    if parsed[0] == "population":
                        field = parsed[1]
                        field_parts = field.split(".",1)
                        if field_parts[0] ==  "Education":
                            population = hw3.population_by_education(current_counties, field_parts[1])
                        elif field_parts[0] ==  "Ethnicities":
                            population = hw3.population_by_ethnicity(current_counties, field_parts[1])
                        else: 
                            population = hw3.population_below_poverty_level(current_counties)
                        print(f"2014 {field} population: {population}")
                    if parsed[0] == "percent":
                        field = parsed[1]
                        field_parts = field.split(".",1)
                        if hw3.population_total(current_counties) == 0: 
                            print("Error: cannot calculat percentage because total population is 0")
                            continue
                        if field_parts[0] ==  "Education":
                            population = hw3.percent_by_education(current_counties, field_parts[1])
                        elif field_parts[0] ==  "Ethnicities":
                            population = hw3.percent_by_ethnicity(current_counties, field_parts[1])
                        else: 
                            population = hw3.percent_below_poverty_level(current_counties)
                        print(f"2014 {field} percentage: {population}")
                except ValueError: 
                    print(f"Error on line {line_number}: invalid operation") 
    except OSError: 
        print(f"Error: could not open {filename}")
if __name__ == "__main__":
    main()      

