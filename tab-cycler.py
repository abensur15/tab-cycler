import time
from selenium import webdriver

# Modificar o navegador abaixo 
# para o navegador de sua preferência
driver = webdriver.Firefox()

# Modificar os links abaixo para os sites 
# que você deseja abrir em abas diferentes
urls = [
    "https://wikipedia.org",
    "https://python.org",
    "https://github.com",
    "https'://stackoverflow.com"
]

driver.get(urls[0])

for url in urls[1:]:
    driver.execute_script(f"window.open('{url}', '_blank');")
    time.sleep(1)

try:
    while True:
        handles = driver.window_handles
        
        for handle in handles:
            driver.switch_to.window(handle)
            print(f"Viewing: {driver.title}")
            time.sleep(5) 
except KeyboardInterrupt:
    print("Tab cycling stopped.")
    driver.quit()