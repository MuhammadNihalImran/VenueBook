import os
import re

def validate_env():
    print("🔍 Validating .env file...")
    
    env_path = '.env'
    if not os.path.exists(env_path):
        print("❌ .env file not found!")
        return

    # Read file manually to avoid dotenv parsing issues masking the problem
    with open(env_path, 'r') as f:
        lines = f.readlines()
        
    db_url = None
    supabase_url = None
    
    for line in lines:
        line = line.strip()
        if line.startswith('DATABASE_URL='):
            db_url = line.split('=', 1)[1]
        elif line.startswith('SUPABASE_URL='):
            supabase_url = line.split('=', 1)[1]

    # Validate DATABASE_URL
    if not db_url:
        print("❌ DATABASE_URL is missing in .env")
    else:
        print("checking DATABASE_URL...")
        if '[' in db_url or ']' in db_url:
            print("❌ Found square brackets '[]' in DATABASE_URL. Please remove placeholders.")
        elif ' ' in db_url:
            print("❌ Found spaces in DATABASE_URL. URLs must not have spaces.")
        elif not db_url.startswith('postgresql://'):
            print("❌ DATABASE_URL must start with 'postgresql://'")
        elif 'your-password' in db_url.lower():
            print("❌ Found 'your-password' placeholder. Please use actual password.")
        else:
            print("✅ DATABASE_URL format looks OK (checked for brackets/spaces)")

    # Validate SUPABASE_URL
    if not supabase_url:
        print("❌ SUPABASE_URL is missing in .env")
    else:
        print("checking SUPABASE_URL...")
        if '[' in supabase_url or ']' in supabase_url:
            print("❌ Found square brackets '[]' in SUPABASE_URL.")
        elif 'your-project-id' in supabase_url:
            print("❌ Found 'your-project-id' placeholder.")
        else:
            print("✅ SUPABASE_URL format looks OK")

if __name__ == "__main__":
    validate_env()
