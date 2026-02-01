import numpy as np
import matplotlib as mt
import pandas as pd

def main():
    jobData = pd.read_csv("jobDistributions.csv")
    

    jobData = jobData["Geography"].fillna(method="ffill")

    #Quebec, Ontario, Alberta and British Columbia 1050 

    #Newfoundland and Labrador, Nova Scotia, New Brunswick, Manitoba and Saskatchewan 350 
    
    #Prince Edward Island 140 

    for province in jobData["Geography"].values:
        print(province)

if __name__ == "__main__":
    main()













'''

Symbol legend:
.., not available for a specific reference period
x, suppressed to meet the confidentiality requirements of the Statistics Act

Footnotes:
1,"To ensure respondent confidentiality, estimates below a certain threshold are suppressed. For Canada, Quebec, Ontario, Alberta and British Columbia suppression is applied to all data below 1,500. The threshold level for Newfoundland and Labrador, Nova Scotia, New Brunswick, Manitoba and Saskatchewan is 500, while in Prince Edward Island, estimates under 200 are suppressed. Census metropolitan areas (CMAs) and economic regions (ERs) use their respective provincial suppression levels mentioned above. Estimates are based on smaller sample sizes the more detailed the table becomes, which could result in lower data quality. "
2,"This new table replaces archived tables 14-10-0384 and 14-10-0419. "
3,"A census metropolitan area (CMA) is formed by one or more adjacent municipalities centred on a population centre (known as the core). A CMA must have a total population of at least 100,000 based on data from the current Census of Population, of which 50,000 or more must live in the core based on adjusted data from the previous census. To be included in the CMA, other adjacent municipalities must have a high degree of integration with the core, as measured by commuting flows derived from data on place of work from the previous census."
4,"Excluding the territories."
5,"In this table, employment characteristics refers to class of worker, industry or occupation of the respondent at their main job. Industry refers to the general nature of the business carried out by the employer for whom the respondent works (main job only). Industry estimates in this table are based on the 2022 North American Industry Classification System (NAICS). Occupation refers to the kind of work persons 15 years of age and over were doing during the reference week, as determined by the kind of work reported and the description of the most important duties of the job. Occupation estimates are based on the 2021 National Occupational Classification (NOC). "
32,"Due to a smaller sample size, estimates for this area may have more sampling variability before September 2025 and should therefore be interpreted with caution.  "
6,"This combines the North American Industry Classification System (NAICS) codes 11 to 33."
7,"Labour Force Survey (LFS) North American Industry Classification System (NAICS) code exception: add group 1100 - Farming - not elsewhere classified (nec). When the type of farm activity cannot be distinguished between crop and livestock, (for example: mixed farming)."
8,"Labour Force Survey (LFS) North American Industry Classification System (NAICS) code exception: add group 2100 - Mining - not elsewhere classified (nec). Whenever the type of mining activity cannot be distinguished."
9,"Also referred to as Natural resources."
10,"This combines the North American Industry Classification System (NAICS) codes 41 to 91."
11,"Formerly "Management of companies and administrative and other support services"."
12,"This combines the National Occupational Classification (NOC) codes 00, 10, 20, 30, 40, 50, 60, 70, 80, and 90."
13,"This combines the National Occupational Classification (NOC) codes 00, 10, 20, 30, 40 and 50."
14,"This combines the National Occupational Classification (NOC) codes 70, 80 and 90."
15,"This combines the National Occupational Classification (NOC) codes 11 to 14."
16,"This combines the National Occupational Classification (NOC) codes 21 to 22."
17,"This combines the National Occupational Classification (NOC) codes 31 to 33."
18,"This combines the National Occupational Classification (NOC) codes 41 to 45."
19,"This combines the National Occupational Classification (NOC) codes 44 to 45."
20,"This combines the National Occupational Classification (NOC) codes 51 to 55."
21,"This combines the National Occupational Classification (NOC) codes 54 to 55."
22,"This combines the National Occupational Classification (NOC) codes 62 to 65."
23,"This combines the National Occupational Classification (NOC) codes 72 to 75."
24,"This combines the National Occupational Classification (NOC) codes 82 to 85."
25,"This combines the National Occupational Classification (NOC) codes 82 to 83."
26,"This combines the National Occupational Classification (NOC) codes 84 to 85."
27,"This combines the National Occupational Classification (NOC) codes 92 to 95."
28,"This combines the National Occupational Classification (NOC) codes 92 to 93."
29,"Those who work for a local, provincial or federal government, for a government service or agency, a crown corporation, or a government funded establishment such as a school (including universities) or hospital."
30,"Those who work as employees of a private firm or business."
31,"Includes both incorporated and unincorporated working owners, self-employed persons who do not have a business and persons working in a family business without pay."



"How to cite: Statistics Canada. Table 14-10-0468-01  Employment characteristics by census metropolitan area, annual"
https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410046801
"How to cite: Statistics Canada. Table 14-10-0468-01  Employment characteristics by census metropolitan area, annual"
https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410046801
'''

