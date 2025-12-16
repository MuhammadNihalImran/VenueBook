import psycopg
import sys

def test_passwords():
    project = "mutaammutwwqsayywyqd"
    host = "aws-1-ap-southeast-1.pooler.supabase.com"
    
    # List of passwords to try (raw strings, will be put in URL)
    passwords = [
        "Amaan%4027665",  # Literal percent
        "Amaan@27665",    # Original
        "VenueBook123"    # Just in case
    ]
    
    print(f"🔐 Testing passwords for {project}...")
    
    for pwd in passwords:
        # Manually encode for URL
        encoded_pwd = pwd.replace("%", "%25").replace("@", "%40")
        
        conn_str = f"postgresql://postgres.{project}:{encoded_pwd}@{host}:6543/postgres"
        print(f"👉 Testing password: '{pwd}' ...", end=" ")
        
        try:
            conn = psycopg.connect(conn_str, connect_timeout=3)
            print("✅ SUCCESS!")
            conn.close()
            return pwd
        except Exception as e:
            msg = str(e)
            if "password authentication failed" in msg:
                print("❌ Auth Failed")
            else:
                print(f"❌ Error: {msg}")

    return None

if __name__ == "__main__":
    found = test_passwords()
    if found:
        print(f"\n🎉 Correct Password is: {found}")
    else:
        print("\n❌ All passwords failed.")
