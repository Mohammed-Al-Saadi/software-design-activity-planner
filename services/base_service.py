import requests
# common base service for api calls and get a JSON response ,request/error handling

class ApiService:
    # wait 20s before timing out 
    TIMEOUT= 20
    

    def _get_json(self,url,params=None):
    #get request to the url 
         response = requests.get(url,
                          params=params,
                          timeout=self.TIMEOUT)  
  
    # if there is a bad response status turn the response to an error 
         response.raise_for_status()
  
  # if success return the json data as a dict  
         return response.json()
  