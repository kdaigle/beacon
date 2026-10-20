import os
import time
import board
import terminalio
import displayio
from adafruit_display_text.label import Label
from adafruit_matrixportal.matrix import Matrix

# Configuration
SOURCE_REPO = os.getenv("STARS_SOURCE_REPO", "owner/repo")
DISPLAY_TIME = 5  # seconds per repo
COUNT_ANIMATION_STEPS = 5  # how many steps to count up
COUNT_ANIMATION_DELAY = 1.0  # delay between count steps (1 second)

# Initialize Matrix display
matrix = Matrix(width=64, height=32, bit_depth=4)
display = matrix.display
display.rotation = 180
display.auto_refresh = False  # Manual refresh to reduce flicker
display.brightness = 0.1

# Create display group
group = displayio.Group()

# Create text labels - vertically centered (height=32, so center ~16)
star_label = Label(
    terminalio.FONT,
    text="",
    color=0xFFFF00,
    x=2,
    y=16,
)
repo_label = Label(
    terminalio.FONT,
    text="",
    color=0x00FFFF,
    x=2,
    y=16,
)
group.append(star_label)
group.append(repo_label)
display.root_group = group

# Show loading screen immediately
star_label.color = 0xFFFFFF
star_label.text = "* Beacon"
display.refresh()
star_label.color = 0xFFFF00  # Reset to yellow for stars

# Network setup (using ESP32 coprocessor)
from adafruit_matrixportal.network import Network
network = Network(status_neopixel=board.NEOPIXEL)

def fetch_stars_file():
    """Fetch the stars file from the configured GitHub repo."""
    url = f"https://raw.githubusercontent.com/{SOURCE_REPO}/main/stars"
    try:
        response = network.fetch(url)
        text = response.text
        repos = [line.strip() for line in text.split("\n") if line.strip() and not line.startswith("#")]
        return repos
    except Exception as e:
        print(f"Error fetching stars file: {e}")
        return []

def fetch_star_count(repo):
    """Fetch star count for a GitHub repository."""
    url = f"https://api.github.com/repos/{repo}"
    try:
        response = network.fetch(url)
        data = response.json()
        return data.get("stargazers_count", 0)
    except Exception as e:
        print(f"Error fetching stars for {repo}: {e}")
        return 0

def format_number(n):
    """Format number with commas (e.g., 1234567 -> 1,234,567)."""
    s = str(n)
    result = ""
    for i, c in enumerate(reversed(s)):
        if i > 0 and i % 3 == 0:
            result = "," + result
        result = c + result
    return result

def show_repo_name(repo):
    """Display the repository name."""
    name = repo.split("/")[-1] if len(repo) > 10 else repo
    star_label.text = ""
    repo_label.text = name[:10]
    display.refresh()
    time.sleep(1.5)

def animate_star_count(target_count):
    """Animate the star count from a lower number up to target."""
    repo_label.text = ""
    
    start = max(0, target_count - COUNT_ANIMATION_STEPS)
    
    for count in range(start, target_count + 1):
        formatted = format_number(count)
        star_label.text = f"* {formatted}"
        display.refresh()
        time.sleep(COUNT_ANIMATION_DELAY)

def main():
    print("GitHub Stars Display Starting...")
    print(f"Source repo: {SOURCE_REPO}")
    
    # Connect to WiFi
    network.connect()
    print("WiFi connected!")
    
    # Initial fetch of repos
    repos = fetch_stars_file()
    if not repos:
        star_label.text = "No repos"
        repo_label.text = "found"
        display.refresh()
        while True:
            time.sleep(10)
    
    print(f"Found {len(repos)} repositories")
    
    # Pre-fetch all star counts
    star_counts = {}
    for repo in repos:
        star_counts[repo] = fetch_star_count(repo)
        print(f"{repo}: {star_counts[repo]} stars")
    
    # Main display loop
    repo_index = 0
    last_refresh = time.monotonic()
    
    while True:
        repo = repos[repo_index]
        stars = star_counts[repo]
        
        # Show repo name first
        show_repo_name(repo)
        
        # Animate star count
        animate_star_count(stars)
        
        # Wait remaining time
        display_start = time.monotonic()
        while time.monotonic() - display_start < DISPLAY_TIME:
            time.sleep(0.1)
        
        # Move to next repo
        repo_index = (repo_index + 1) % len(repos)
        
        # Refresh star counts every 5 minutes
        if time.monotonic() - last_refresh > 300:
            for r in repos:
                star_counts[r] = fetch_star_count(r)
            last_refresh = time.monotonic()

main()
