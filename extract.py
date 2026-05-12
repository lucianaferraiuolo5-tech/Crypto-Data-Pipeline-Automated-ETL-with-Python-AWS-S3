import requests 
import logging


def extract_data():
    url = "https://api.coingecko.com/api/v3/simple/price"
    
    params = {
        "ids":"bitcoin,ethereum",
        "vs_currencies":"usd"
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        
        #verificamos que la respuesta sea exitosa
        response.raise_for_status()
        
        data = response.json()
        logging.info(f"Data extracted from API: {list(data.keys())}")
        return data
    
    except requests.exceptions.Timeout:
        logging.error("API request timed out")
        raise
    
    except requests.exceptions.HTTPError as e:
        logging.error(f"API returned error: {e.response.status_code}")
        raise
    
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        raise
    
