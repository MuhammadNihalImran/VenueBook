import psycopg
import sys

def probe():
    project = "mutaammutwwqsayywyqd"
    password = "Amaan%4027665"
    regions = ["us-east-1", "eu-west-1", "eu-west-2", "ca-central-1", "ap-northeast-1"]
    
    print(f"🔍 Probing regions for project {project}...")
    sys.stdout.flush()
    
    for region in regions:
        host = f"aws-0-{region}.pooler.supabase.com"
        conn_str = f"postgresql://postgres.{project}:{password}@{host}:6543/postgres"
        
        print(f"👉 Testing {region}...", end=" ")
        try:
            conn = psycopg.connect(conn_str, connect_timeout=3)
            print("✅ SUCCESS! Connected!")
            conn.close()
            return region
        except Exception as e:
            msg = str(e)
            if "Tenant or user not found" in msg:
                 print("❌ Wrong Region (Tenant not found)")
            elif "password authentication failed" in msg:
                 print("✅ CORRECT REGION! (But password verification failed)")
                 # This means we found the server, just auth issue (or maybe password is actually correct but something else)
                 # Actually if auth failed, we found the region.
                 return region
            elif "getaddrinfo failed" in msg:
                 print("❌ DNS Error")
            else:
                 print(f"❌ Error: {msg}")

    return None

if __name__ == "__main__":
    found_region = probe()
    if found_region:
        print(f"\n🎉 FOUND REGION: {found_region}")
        # Write to .env automatically? No, let's just tell the user.
    else:
        print("\n❌ Could not find project in common regions.")
