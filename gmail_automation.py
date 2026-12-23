# Gmail Account Creation Automation Script - Version 1.1.0
# Original script by Abdelhakim Khaouiti (khaouitiabdelhakim on GitHub)
# Account Creation Automation Script - Version 1.1.0
# Original script by Abdelhakim Khaouiti (khaouitiabdelhakim on GitHub)
# This is a modification by Facundo Palomanes to fix an error of a month dropdown in creation and a proxy to make it from different locations
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
import random
import time
from datetime import datetime, timedelta
from unidecode import unidecode

# List of realistic user agents for rotation
USER_AGENTS = [
    # Chrome 120 - Windows 10
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    # Chrome 120 - Windows 11
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.2210.61",
    # Firefox 121 - Windows 10
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    # Chrome 119 - macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    # Safari 17 - macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    # Chrome 119 - Linux
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    # Edge 119 - Windows 11
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.2151.65",
    # Firefox 120 - Windows 11
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
]

# This code is almost working, needs to be tested with a phone number generator that works and a verification code receiver
# with these everyone with ia and time can code it and it will work. If you need any help or don't undestand something, you can contact me on my discord: darshed or my linkedIn: https://www.linkedin.com/in/facundo-palomanes-2b1a4b1b5/

def hide_driver_properties(driver):
    """Spoof driver properties to appear like a real user session"""
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
    driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
    # Override Chrome properties
    driver.execute_script("""
        Object.defineProperty(navigator, 'hardwareConcurrency', {get: () => 8});
        Object.defineProperty(navigator, 'maxTouchPoints', {get: () => 0});
    """)

def main():
    
    #proxy = ["ip:port", "ip:port"]#if you want to use a proxy, you can uncomment the next line and put your proxy list, I recommend using a socks5 proxy
    # Here is a page that can provide you with free proxies: http://free-proxy.cz/en/proxylist/country/all/socks5/ping/all/2
    
    # Chrome options with stealth enhancements to avoid bot detection
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--ignore-certificate-errors")
    
    # Use a random user agent from the rotation list for better stealth
    random_user_agent = random.choice(USER_AGENTS)
    chrome_options.add_argument(f"user-agent={random_user_agent}")
    
    # Exclude automation flags
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    # WebDriver service
    service = ChromeService('chromedriver.exe')
    driver = webdriver.Chrome(options=chrome_options)
    
    # Apply stealth techniques to hide automation
    hide_driver_properties(driver)
    
    #change the names to spanic ones down below you can see the list of french names
    first_names = [
        # Male names
        "Aarav", "Aarush", "Abhay", "Abhinav", "Aditya", "Advait", "Agastya", "Ajay",
        "Akash", "Akshay", "Amar", "Amit", "Amol", "Anand", "Aniket", "Anirudh",
        "Anish", "Ankit", "Ankur", "Anmol", "Arjun", "Arnav", "Arun", "Ashish",
        "Ashok", "Atharv", "Avinash", "Ayush", "Badal", "Balaji", "Bharat", "Bhaskar",
        "Chandan", "Chetan", "Chirag", "Darshan", "Deepak", "Dev", "Dhruv", "Dinesh",
        "Gaurav", "Girish", "Harish", "Harsh", "Hemant", "Himanshu", "Ishan", "Jatin",
        "Jayant", "Karan", "Karthik", "Kaushik", "Keshav", "Krishna", "Kunal", "Lakshya",
        "Lokesh", "Madhav", "Mahesh", "Manish", "Mayank", "Mihir", "Mohit", "Mukesh",
        "Nakul", "Naman", "Nandan", "Naveen", "Neeraj", "Nikhil", "Nilesh", "Nirav",
        "Omkar", "Pankaj", "Parth", "Pranav", "Prashant", "Prateek", "Prem", "Rahul",
        "Raj", "Rajesh", "Rakesh", "Ranjit", "Rishabh", "Rohan", "Rohit", "Sachin",
        "Sagar", "Sahil", "Sameer", "Sandeep", "Sanjay", "Saurabh", "Shashank", "Shivam",
        "Shreyas", "Siddharth", "Sourav", "Subham", "Sudhanshu", "Sujit", "Sumit", "Suraj",
        "Suresh", "Tanmay", "Tarun", "Uday", "Utkarsh", "Vaibhav", "Varun", "Vedant",
        "Venkatesh", "Vijay", "Vikram", "Vinay", "Vishal", "Vivek", "Yash", "Yogesh",
        "Abhishek", "Anupam", "Arindam", "Bikash", "Debashish", "Kaushal", "Pradeep", "Ritwik",
        "Satyajit", "Soumya", "Tushar", "Umesh", "Vishwanath", "Yuvraj",

        # Female names
        "Aadhya", "Aakanksha", "Aarohi", "Aarti", "Aditi", "Aishwarya", "Akanksha", "Akshara",
        "Amrita", "Ananya", "Anika", "Anjali", "Ankita", "Anushka", "Aparna", "Arpita",
        "Ashwini", "Avani", "Bhavana", "Bhavya", "Charu", "Deepa", "Deepika", "Devika",
        "Diya", "Divya", "Durga", "Esha", "Gayatri", "Geeta", "Gitanjali", "Harini",
        "Ira", "Ishita", "Jaya", "Janani", "Kajal", "Kalpana", "Kamala", "Kavita",
        "Kavya", "Keerthana", "Khushi", "Kirti", "Komal", "Lakshmi", "Lavanya", "Madhavi",
        "Madhuri", "Mahima", "Mala", "Malavika", "Manisha", "Meera", "Megha", "Mitali",
        "Mounika", "Mrinalini", "Mythili", "Nandini", "Navya", "Neha", "Nikita", "Nisha",
        "Pallavi", "Parul", "Pooja", "Prachi", "Pragya", "Pranali", "Pratibha", "Priya",
        "Radhika", "Rajani", "Rashmi", "Rekha", "Rhea", "Ritu", "Riya", "Rohini",
        "Sakshi", "Saloni", "Sandhya", "Sanjana", "Sarika", "Shalini", "Shilpa", "Shraddha",
        "Shreya", "Shruti", "Simran", "Sneha", "Sonali", "Soumya", "Sravani", "Srishti",
        "Sujata", "Swati", "Tanvi", "Trisha", "Uma", "Vaishali", "Vandana", "Varsha",
        "Vidya", "Vijaya", "Yamini", "Zoya", "Aparajita", "Arundhati", "Bhumika", "Chandana",
        "Debjani", "Ipsita", "Ishani", "Madhumita", "Moumita", "Payal", "Piyali", "Rupali",
        "Sanchari", "Sangita", "Sharmila", "Sohini", "Suchitra", "Tanuja", "Tanushree", "Urvashi"
    ]

    last_names = [
        # Common Indian surnames
        "Agarwal", "Agrawal", "Ahluwalia", "Ahuja", "Anand", "Arora", "Arya", "Bajaj",
        "Bansal", "Batra", "Bedi", "Bhatia", "Bhattacharya", "Bhardwaj", "Chandra", "Chawla",
        "Chopra", "Das", "Datta", "Desai", "Deshmukh", "Dey", "Dhawan", "Dubey",
        "Dwivedi", "Gandhi", "Ghosh", "Goel", "Gokhale", "Goyal", "Gupta", "Jain",
        "Jaiswal", "Jha", "Joshi", "Kapoor", "Kapur", "Khanna", "Khatri", "Kulkarni",
        "Kumar", "Lal", "Mahajan", "Malhotra", "Mehta", "Mishra", "Modi", "Mukherjee",
        "Nair", "Nanda", "Pandey", "Pandit", "Patel", "Pillai", "Prasad", "Rao",
        "Rastogi", "Reddy", "Roy", "Saha", "Saxena", "Sen", "Shah", "Sharma",
        "Shetty", "Shukla", "Singh", "Sinha", "Soni", "Srivastava", "Thakur", "Tiwari",
        "Trivedi", "Varma", "Verma", "Yadav",

        # Bengali surnames
        "Banerjee", "Bandyopadhyay", "Basak", "Basu", "Chakraborty", "Chatterjee", "Chowdhury",
        "Ganguly", "Halder", "Kundu", "Majumdar", "Mondal", "Mitra", "Pal", "Paul",
        "Sarkar", "Bhowmik", "Bhattacharjee", "Bose", "Dutta", "Ghoshal", "Lahiri",
        "Mandal", "Nandi", "Sanyal", "Sengupta", "Tagore",

        # South Indian surnames
        "Acharya", "Adiga", "Ananth", "Bhat", "Chari", "Choudhary", "Gowda", "Hegde",
        "Kamath", "Kannan", "Krishnan", "Menon", "Naidu", "Nambiar", "Nayak", "Pai",
        "Panicker", "Poojary", "Rajan", "Ramakrishnan", "Ranganathan", "Sastry", "Shankar",
        "Subramanian", "Swamy", "Varadarajan", "Vasudevan", "Venkataraman", "Venkatesan",
        "Vishwanathan", "Iyer", "Iyengar", "Pattabhi", "Madhavan", "Murthy", "Shenoy",
        "Udupa", "Kamat", "Balakrishnan", "Chandrasekar",

        # Marathi and western Indian surnames
        "Abhyankar", "Apte", "Bhosale", "Chavan", "Dandekar", "Deshpande", "Gokhale",
        "Jadhav", "Joshi", "Kale", "Karmarkar", "Karnik", "Khot", "Kshirsagar",
        "Mahadik", "Mane", "More", "Patil", "Pawar", "Phadke", "Ranade", "Salunkhe",
        "Sawant", "Shinde", "Soman", "Tendulkar", "Thorat", "Wagh",

        # Punjabi and North Indian surnames
        "Anand", "Atwal", "Bal", "Bansal", "Bhatnagar", "Chadha", "Chauhan", "Gill",
        "Grewal", "Kohli", "Mann", "Narula", "Puri", "Sandhu", "Sethi", "Sidhu",
        "Sodhi", "Talwar", "Walia", "Wadhwa", "Chauhan", "Rathore", "Rajput",

        # Assamese, Odia and northeastern Indian surnames
        "Baruah", "Bora", "Gogoi", "Hazarika", "Saikia", "Bhuyan", "Kalita",
        "Mahanta", "Pattnaik", "Mohanty", "Nayak", "Sahoo", "Samal", "Pradhan",
        "Behera", "Mishra", "Rout", "Sahu", "Borah", "Deka",

        # Additional Indian surnames
        "Achrekar", "Bajaj", "Barman", "Bhowal", "Chakrabarti", "Chakrabarty", "Dhar",
        "Garg", "Gaur", "Ghosh Roy", "Goswami", "Haldar", "Kashyap", "Khandelwal",
        "Lohia", "Mathur", "Nigam", "Oberoi", "Purohit", "Raghavan", "Raghunathan",
        "Raman", "Rana", "Rath", "Raut", "Rizvi", "Sachdeva", "Sarin", "Shastri",
        "Sikdar", "Suri", "Vaidya", "Vohra", "Wankhede", "Zutshi"
    ]

    # Randomly select a first name and a last name
    your_first_name = random.choice(first_names)
    your_last_name = random.choice(last_names)

    # Generate a random number
    random_number = random.randint(1000, 9999)

    # Retirer les accents des prénoms et nom de famille
    your_first_name_normalized = unidecode(your_first_name).lower() 
    your_last_name_normalized = unidecode(your_last_name).lower()


    your_username = f"{your_first_name_normalized}.{your_last_name_normalized}{random_number}" #remove accents from first and last names

    #your_birthday = "02 3 1989" #dd m yyyy exp : 24 11 2003 # you should put a random number here or behind is the logical for random birthdays
    your_birthday = random_birthday()
    #your_gender = "2" # 1:F 2:M 3:Not say 4:Custom # behind is a random gender generator
    your_gender = random.choice(["male", "female", "other"]) #random gender generator 
    your_password = "P@ssWoRd910." # default password
    
    success = fill_form(driver, your_username, your_password, your_first_name, your_last_name, your_birthday, your_gender)
    if success:
        print(f"Gmail account created successfully!")
    else:
        print(f"Gmail account creation failed - check error above")
    driver.quit()

def fill_form(driver, your_username, your_password ,your_first_name, your_last_name, your_birthday, your_gender):
    try:
        driver.get("https://accounts.google.com/signup/v2/createaccount?flowName=GlifWebSignIn&flowEntry=SignUp")
        wait = WebDriverWait(driver, 20)
        
        fill_name(driver, wait ,your_first_name, your_last_name)
        
        fill_birthday_and_gender(driver, wait, your_birthday, your_gender)
        
        timeSleep(3, 6)
        fill_gmailaddress(driver, wait, your_username)
        
        fill_password(driver, wait, your_password)
        timeSleep(4, 7)
        
        # this part i think is not working
        if driver.find_elements(By.ID, "phoneNumberId"):
            wait.until(EC.element_to_be_clickable((By.ID, "phoneNumberId")))
            phonenumber_field = driver.find_element(By.ID, "phoneNumberId")
            phonenumber_field.clear()
            phonenumber_field.send_keys("+2126" + str(random.randint(10000000, 99999999)))
            next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-vQzf8d")
            next_button.click()
            timeSleep(4, 7)
            ok = not driver.find_element(By.CLASS_NAME, "AfGCob")
            while not ok:
                try:
                    phonenumber_field.clear()
                    phonenumber_field.send_keys("+2126" + str(random.randint(10000000, 99999999)))
                    next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-vQzf8d")
                    next_button.click()
                    timeSleep(5, 8)
                    ok = not driver.find_element(By.CLASS_NAME, "AfGCob")
                except:
                    pass
        else:
            # Skip phone number and recovery email steps
            try:
                skip_buttons = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//button[.//span[text()='Skip now' or text()='Omitir' or .//span[contains(text(), 'Skip') or contains(text(), 'Omitir')]]]")))
                for button in skip_buttons:
                    button.click()
                    time.sleep(1)
            except:
                pass

        # Agree to terms
        agree_button = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button span.VfPpkd-vQzf8d")))
        agree_button.click()
        # Enter and confirm password
        print(f"Your Gmail successfully created:\n{{\ngmail: {your_username}@gmail.com\npassword: {your_password}\n}}")
        with open("output.txt", "a") as f:
            f.write(f"Email: {your_username}@gmail.com\nPassword: {your_password}\n\n")
        return True  # Return success
    except Exception as e:
        print("Failed to create your Gmail, Sorry")
        print(e)
        return False  # Return failure

#--------------------------------------------------------- fill functions -------------------------------------------------------------
def fill_name(driver, wait, your_first_name, your_last_name):
    # Fill in name fields
    first_name = wait.until(EC.presence_of_element_located((By.NAME, "firstName")))
    first_name = driver.find_element(By.NAME, "firstName")
    last_name = driver.find_element(By.NAME, "lastName")
    first_name.clear()
    first_name.send_keys(your_first_name)
    last_name.clear()
    last_name.send_keys(your_last_name)
    next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-LgbsSe")
    next_button.click()
    print("full name fields filled successfully")

def fill_birthday_and_gender(driver, wait,your_birthday, your_gender):
    # Wait for birthday fields to be visible
    wait.until(EC.visibility_of_element_located((By.NAME, "day")))

    # Fill in birthday
    your_day, your_month, your_year = your_birthday.split()

    # Click en el selector del mes (div)
    month_div = wait.until(EC.element_to_be_clickable((By.ID, "month")))
    month_div.click()

    # Search the div instead of the select element
    month_option = wait.until(EC.element_to_be_clickable((
        By.XPATH, f"//li[@role='option' and @data-value='{int(your_month)}']"
    )))
    month_option.click()

    # 
    day_field = driver.find_element(By.ID, "day")
    day_field.clear()
    day_field.send_keys(your_day)

    year_field = driver.find_element(By.ID, "year")
    year_field.clear()
    year_field.send_keys(your_year)


    #This change in every language, so you should change it to your language
    gender_map = { 
        "male": "Male",
        "female": "Female",
        "other": "Rather not say",
        "custom": "Custom"
    }

    gender_key = str(your_gender).lower() if your_gender else "other"
    gender_visible_text = gender_map.get(gender_key, "Rather not say")

    gender_div = wait.until(EC.element_to_be_clickable((By.ID, "gender")))
    gender_div.click()

    gender_option = wait.until(EC.element_to_be_clickable((
        By.XPATH, f"//li[@role='option' and .//span[text()='{gender_visible_text}']]"
    )))

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", gender_option)
    timeSleep(1, 3)  # Wait before clicking
    gender_option.click()

    next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-LgbsSe")
    next_button.click()

    print("Birthday filled successfully")

def fill_gmailaddress(driver, wait, your_username):
    custom_buttons = driver.find_elements(By.XPATH, "//div[contains(text(), 'Crear dirección de Gmail personalizada')]") # this texts change in every language, so you should change it to your language
    if custom_buttons:
        custom_buttons[0].click()

    if driver.find_elements(By.CLASS_NAME, "uxXgMe"):
        create_own_option = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[jsname='CeL6Qc']")))
        create_own_option.click()

    wait.until(EC.element_to_be_clickable((By.NAME, "Username")))
    username_field = driver.find_element(By.NAME, "Username")
    username_field.clear()
    username_field.send_keys(your_username)
    next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-LgbsSe")
    next_button.click()
    print("Gmail address filled successfully")

def fill_password(driver, wait, your_password):
    password_field = wait.until(EC.visibility_of_element_located((By.NAME, "Passwd")))
    password_field.clear()
    password_field.send_keys(your_password)
    confirm_passwd_div = driver.find_element(By.ID, "confirm-passwd")
    password_confirmation_field = confirm_passwd_div.find_element(By.NAME, "PasswdAgain")
    password_confirmation_field.clear()
    password_confirmation_field.send_keys(your_password)
    next_button = driver.find_element(By.CLASS_NAME, "VfPpkd-LgbsSe")
    next_button.click()
    print("Password filled successfully")

#--------------------------------------------------------- extra functions -------------------------------------------------------------
def random_birthday(min_age=18, max_age=70):
    today = datetime.today()

    start_date = datetime(today.year - max_age, 1, 1)
    end_date = datetime(today.year - min_age, 12, 31)

    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    birth_date = start_date + timedelta(days=random_days)
    
    return f"{birth_date.day} {birth_date.month} {birth_date.year}" # random birthday from 18 to 70 years old, format: "dd mm yyyy"

def timeSleep(min_val, max_val=None): 
    if max_val is None:
        max_val = min_val + 4
    time.sleep(random.randint(min_val, max_val))  # increased random delay to avoid detection

#initialize script
if __name__ == "__main__":
    main()

#French last and first names, im using spanish ones
# first_names = [
#     "Amélie", "Antoine", "Aurélie", "Benoît", "Camille", "Charles", "Chloé", "Claire", "Clément", "Dominique",
#     "Élodie", "Émilie", "Étienne", "Fabien", "François", "Gabriel", "Hélène", "Henri", "Isabelle", "Jules",
#     "Juliette", "Laurent", "Léa", "Léon", "Louise", "Lucas", "Madeleine", "Marc", "Margaux", "Marie",
#     "Mathieu", "Nathalie", "Nicolas", "Noémie", "Olivier", "Pascal", "Philippe", "Pierre", "Raphaël", "René",
#     "Sophie", "Stéphane", "Suzanne", "Théo", "Thomas", "Valentin", "Valérie", "Victor", "Vincent", "Yves",
#     "Zoé", "Adèle", "Adrien", "Alexandre", "Alice", "Alix", "Anatole", "André", "Angèle", "Anne",
#     "Baptiste", "Basile", "Bernard", "Brigitte", "Céleste", "Céline", "Christophe", "Cyril", "Denis", "Diane",
#     "Édouard", "Éléonore", "Émile", "Félix", "Florence", "Georges", "Gérard", "Guillaume", "Hugo", "Inès",
#     "Jacques", "Jean", "Jeanne", "Joséphine", "Julien", "Laure", "Lucie", "Maëlle", "Marcel", "Martine",
#     "Maxime", "Michel", "Nina", "Océane", "Paul", "Perrine", "Quentin", "Romain", "Solène", "Thérèse"
# ]
# last_names = [
#     "Leroy", "Moreau", "Bernard", "Dubois", "Durand", "Lefebvre", "Mercier", "Dupont", "Fournier", "Lambert",
#     "Fontaine", "Rousseau", "Vincent", "Muller", "Lefèvre", "Faure", "André", "Gauthier", "Garcia", "Perrin",
#     "Robin", "Clement", "Morin", "Nicolas", "Henry", "Roussel", "Mathieu", "Garnier", "Chevalier", "François",
#     "Legrand", "Gérard", "Boyer", "Gautier", "Roche", "Roy", "Noel", "Meyer", "Lucas", "Gomez",
#     "Martinez", "Caron", "Da Silva", "Lemoine", "Philippe", "Bourgeois", "Pierre", "Renard", "Girard", "Brun",
#     "Gaillard", "Barbier", "Arnaud", "Martins", "Rodriguez", "Picard", "Roger", "Schmitt", "Colin", "Vidal",
#     "Dupuis", "Pires", "Renaud", "Renault", "Klein", "Coulon", "Grondin", "Leclerc", "Pires", "Marchand",
#     "Dufour", "Blanchard", "Gillet", "Chevallier", "Fernandez", "David", "Bouquet", "Gilles", "Fischer", "Roy",
#     "Besson", "Lemoine", "Delorme", "Carpentier", "Dumas", "Marin", "Gosselin", "Mallet", "Blondel", "Adam",
#     "Durant", "Laporte", "Boutin", "Lacombe", "Navarro", "Langlois", "Deschamps", "Schneider", "Pasquier", "Renaud"
# ]