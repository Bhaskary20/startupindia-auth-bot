import requests
import json
import jwt  
import time



def register_user(user_data):
    """
    [Step 1] Sends user details to the registration endpoint to initiate the process.
    """
    print("\n--- [Step 1] Attempting to Register New User ---")
    
    
    temp_id = user_data["emailId"].split('@')[0]
    api_url = f"https://api.startupindia.gov.in/sih/api/noauth/signup/{temp_id}/register"
    
    payload = {
        "firstName": user_data["firstName"],
        "lastName": user_data["lastName"],
        "nationality": user_data["nationality"],
        "mobileNumber": user_data["mobileNumber"],
        "emailId": user_data["emailId"],
        "password": user_data["password"],
        "confirmPassword": user_data["confirmPassword"]
    }

    # Add browser-like headers to avoid being blocked by the firewall (WAF).
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Content-Type": "application/json",
        "Origin": "https://www.startupindia.gov.in",
        "Referer": "https://www.startupindia.gov.in/"
    }
    
    print(f"Registering with details: {json.dumps(payload, indent=2)}")
    print(f"Sending POST request to: {api_url}")

    try:
        response = requests.post(url=api_url, json=payload, headers=headers)
        print(f"Server Response Status: {response.status_code}")
        
        if response.ok:
            print("SUCCESS: Registration request sent. OTPs should be sent to your mobile and email.")
            return True
        else:
            print(f"FAILED: Registration failed. Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"ERROR: An exception occurred during registration: {e}")
        return False

def verify_mobile_otp(mobile_number):
    """
    [Step 2] Prompts for mobile OTP and sends it for verification.
    """
    print("\n--- [Step 2] Verifying Mobile OTP ---")
    otp = input("Please enter the OTP you received on your MOBILE PHONE: ")
    api_url = f"https://api.startupindia.gov.in/sih/api/noauth/signup/verifySns?mno={mobile_number}&otp={otp}"
    
    # Add browser-like headers.
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Referer": "https://www.startupindia.gov.in/"
    }

    print(f"Sending GET request to verify OTP for mobile number: {mobile_number}")
    try:
        response = requests.get(url=api_url, headers=headers)
        print(f"Server Response Status: {response.status_code}")
        if response.ok:
            print("SUCCESS: Mobile number verified successfully!")
            return True
        else:
            print(f"FAILED: Mobile OTP verification failed. Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"ERROR: An exception occurred during mobile OTP verification: {e}")
        return False

def verify_email_otp(user_data):
    """
    [Step 3] Prompts for email OTP and sends it for final user verification.
    """
    print("\n--- [Step 3] Verifying Email OTP ---")
    otp = input("Please enter the OTP you received in your EMAIL: ")
    api_url = "https://api.startupindia.gov.in/sih/api/noauth/sihUser/verify"
    
    payload = {
        "emailId": user_data["emailId"],
        "otp": otp 
    }
    
    # Add browser-like headers.
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Content-Type": "application/json",
        "Origin": "https://www.startupindia.gov.in",
        "Referer": "https://www.startupindia.gov.in/"
    }
    
    print(f"Sending POST request to: {api_url}")
    try:
        response = requests.post(url=api_url, json=payload, headers=headers)
        print(f"Server Response Status: {response.status_code}")
        if response.ok:
            print("SUCCESS: Email verified and user account is now active.")
            return True
        else:
            print(f"FAILED: Email OTP verification failed. Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"ERROR: An exception occurred during email OTP verification: {e}")
        return False

def login_and_get_token(email, password):
    """
    [Step 4] Logs in the verified user to get an authorization token.
    """
    print("\n--- [Step 4] Logging In to Get Auth Token ---")
    
    api_url = "https://seedfundapi.startupindia.gov.in:3535/api/investindiaLogin"
    
    payload = {"email": email, "password": password}

    # Add browser-like headers.
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Content-Type": "application/json",
        "Origin": "https://seedfund.startupindia.gov.in", 
        "Referer": "https://seedfund.startupindia.gov.in/"
    }

    print(f"Attempting login for user: {email}")
    try:
        response = requests.post(url=api_url, json=payload, headers=headers)
        print(f"Server Response Status: {response.status_code}")
        if response.ok:
            token = response.json().get("token") 
            if token:
                print("SUCCESS: Login successful. Auth Token received!")
                return token
            else:
                print("FAILED: Login response did not contain a token.")
                return None
        else:
            print(f"FAILED: Login failed. Response: {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"ERROR: An exception occurred during login: {e}")
        return None

def submit_dummy_application(auth_token):
    """
    [Step 5 - Placeholder] Demonstrates how to use the auth token.
    """
    print("\n--- [Step 5] Submitting Application with Auth Token ---")
    if not auth_token:
        print("Cannot submit application, auth token is missing.")
        return

    
    api_url = "https://api.startupindia.gov.in/sih/api/auth/application/submit" 
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    }
    payload = {"startupName": "My Awesome Idea", "sector": "Technology"}

    print(f"Submitting application to {api_url} with token.")
    print("This is a demonstration. No real request will be sent in this placeholder.")
    # In a real scenario, you would uncomment the following lines:
    # try:
    #     response = requests.post(url=api_url, json=payload, headers=headers)
    #     if response.ok:
    #         print("SUCCESS: Application submitted successfully!")
    #     else:
    #         print(f"FAILED: Application submission failed. Response: {response.text}")
    # except requests.exceptions.RequestException as e:
    #     print(f"ERROR: An exception occurred during submission: {e}")


# --- Main Workflow ---

def run_full_workflow():
    """
    Orchestrates the entire real-world registration and login workflow.
    """
    print("===== Starting Full Registration & Authentication Workflow =====")
    
    user_details = {
        "firstName": "Steve",
        "lastName": "Smith",
        "nationality": "Indian",
        "emailId": "bhaskarjyotiy20@gmail.com",
        "mobileNumber": "6003382778", 
        "password": "aVeryComplexPassword123!",
        "confirmPassword": "aVeryComplexPassword123!"
    }
    
    if register_user(user_details):
        if verify_mobile_otp(user_details["mobileNumber"]):
            if verify_email_otp(user_details):
                token = login_and_get_token(user_details["emailId"], user_details["password"])
                if token:
                    submit_dummy_application(token)
                else:
                    print("\nCRITICAL FAILURE: Could not obtain auth token after verification.")
            else:
                print("\nCRITICAL FAILURE: Could not verify email OTP.")
        else:
            print("\nCRITICAL FAILURE: Could not verify mobile OTP.")
    else:
        print("\nCRITICAL FAILURE: Could not complete initial registration step.")

    print("\n===== Workflow Finished =====")


if __name__ == "__main__":
    run_full_workflow()

