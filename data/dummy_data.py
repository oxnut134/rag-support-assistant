"""
Dummy data: 20 past support tickets and 15 knowledge base articles.
Used to seed the ChromaDB vector stores for the RAG pipeline.
"""

PAST_TICKETS = [
    {
        "id": "TKT-001",
        "category": "network",
        "title": "VPN Authentication Failure",
        "description": "I can't connect to the corporate VPN from home. Every time I enter my credentials I get 'Authentication failed'. I've checked my username and password multiple times. This started this morning and I can't get any work done.",
        "resolution": "1. Verify username format: use DOMAIN\\\\username (e.g., CORP\\\\jsmith)\n2. Ensure your MFA authenticator app OTP is current (30-second refresh)\n3. Clear VPN client cache: VPN client > Settings > Advanced > Clear Credentials Cache\n4. Log out of all corporate applications and retry\n5. Reset your password at https://password.company.com if still failing\n6. Call IT Service Desk (ext. 5555) if account needs manual unlock",
        "severity": "high",
        "tags": ["vpn", "authentication", "mfa", "remote-work"],
    },
    {
        "id": "TKT-002",
        "category": "software",
        "title": "Microsoft Teams Crashes on Startup",
        "description": "Teams crashes immediately when I open it with no error message. This started right after the Windows security update pushed last night. Other Office apps work fine. I've already restarted my computer twice.",
        "resolution": "1. Clear Teams cache: Win+R > %appdata%\\\\Microsoft\\\\Teams > delete all folder contents\n2. Also clear: %localappdata%\\\\Microsoft\\\\Teams > delete cache subfolder\n3. Sign out of all Microsoft 365 accounts at account.microsoft.com\n4. Run Teams as Administrator: right-click icon > Run as administrator\n5. Repair via Control Panel > Programs > Microsoft Teams > Repair\n6. Last resort: uninstall Teams, restart PC, reinstall from https://teams.microsoft.com/download",
        "severity": "high",
        "tags": ["teams", "microsoft", "crash", "windows-update"],
    },
    {
        "id": "TKT-003",
        "category": "network",
        "title": "Cannot Access Network Shared Drive",
        "description": "I can't access the S: drive I normally use for shared project files. I get 'Network path not found' or 'Access denied'. I was able to access it yesterday. My internet is working fine.",
        "resolution": "1. Verify you are connected to corporate network or VPN\n2. Try by IP: File Explorer address bar > \\\\\\\\192.168.1.50\\\\share\n3. Re-map drive: right-click This PC > Map Network Drive > re-enter share path\n4. Flush DNS: Command Prompt as admin > ipconfig /flushdns\n5. Disconnect and reconnect the mapped drive\n6. Check with your manager if permissions were recently changed\n7. Submit ticket with specific share path and error message for admin review",
        "severity": "medium",
        "tags": ["shared-drive", "network", "access-denied", "file-share"],
    },
    {
        "id": "TKT-004",
        "category": "software",
        "title": "Outlook Not Receiving New Emails",
        "description": "My Outlook hasn't received new emails since 9 AM today. I can send emails fine and colleagues confirm they are sending to me. My phone shows new emails in the same account but Outlook desktop is not updating.",
        "resolution": "1. Force sync: press F9 or Send/Receive > Send/Receive All Folders\n2. Check Offline Mode: File menu > ensure 'Work Offline' is NOT checked\n3. Check Focused Inbox: verify both Focused and Other tabs under View > Show Focused Inbox\n4. Verify Exchange connectivity: File > Account Settings > check status shows 'Connected'\n5. Rebuild OST: rename .ost file to .ost.old in AppData\\\\Local\\\\Microsoft\\\\Outlook, restart Outlook\n6. Run Microsoft Support and Recovery Assistant if none of the above helps",
        "severity": "medium",
        "tags": ["outlook", "email", "exchange", "sync"],
    },
    {
        "id": "TKT-005",
        "category": "account",
        "title": "Account Locked Out After Failed Password Attempts",
        "description": "I've been locked out of my Windows account. I mistyped my password too many times this morning. I can't log in to my workstation and I have an urgent meeting in 30 minutes.",
        "resolution": "1. Call IT Service Desk immediately for urgent unlock: ext. 5555 (24/7)\n2. IT admin will unlock account via Active Directory Users and Computers\n3. Meanwhile log in from another device using your same credentials\n4. After unlock, reset password immediately at https://password.company.com\n5. Update saved password in browser, mobile apps, and VPN client\n6. Enable self-service password reset at https://sspr.company.com to handle future lockouts yourself",
        "severity": "critical",
        "tags": ["account", "lockout", "password", "active-directory"],
    },
    {
        "id": "TKT-006",
        "category": "hardware",
        "title": "Laptop Battery Not Charging",
        "description": "My laptop battery stopped charging. The charger light is on but battery percentage keeps dropping. It was at 45% this morning and is now at 20%. My laptop is a Dell Latitude 7420, about 18 months old.",
        "resolution": "1. Power cycle charger: unplug from both laptop and wall, wait 30 seconds, reconnect\n2. Try a different power outlet\n3. Remove battery if accessible, wait 10 seconds, reinsert\n4. Update battery driver: Device Manager > Batteries > Microsoft ACPI-Compliant System > Update driver\n5. Run Dell battery diagnostic: Dell SupportAssist > Run Now > Battery test\n6. Check battery health: CMD as admin > powercfg /batteryreport > open the HTML report\n7. If battery health is below 80%, submit hardware replacement request via IT Portal",
        "severity": "medium",
        "tags": ["battery", "hardware", "laptop", "dell"],
    },
    {
        "id": "TKT-007",
        "category": "hardware",
        "title": "External Monitor Not Detected",
        "description": "My second monitor suddenly shows 'No Signal' even though I haven't changed anything. I've tried pressing the input button on the monitor. This is my main work setup and I need dual monitors.",
        "resolution": "1. Press Win+P > select 'Extend' to force display detection\n2. Disconnect and firmly reconnect the video cable (HDMI/DisplayPort/USB-C)\n3. Test with a different cable or a different port on your dock/laptop\n4. Update graphics driver: Device Manager > Display Adapters > right-click > Update driver\n5. Right-click desktop > Display Settings > Detect displays\n6. Check docking station firmware update via vendor utility\n7. Test monitor with another device to isolate whether monitor or cable is faulty",
        "severity": "medium",
        "tags": ["monitor", "display", "hardware", "dual-monitor"],
    },
    {
        "id": "TKT-008",
        "category": "network",
        "title": "WiFi Keeps Disconnecting Every Few Minutes",
        "description": "My WiFi drops every 5-10 minutes and I have to reconnect manually each time. Very disruptive during video calls. Other team members on my floor don't have this issue. I'm on the 2nd floor of Building B.",
        "resolution": "1. Forget and reconnect to the WiFi network: Settings > Network > WiFi > forget > reconnect\n2. Update network adapter driver: Device Manager > Network Adapters > WiFi adapter > Update driver\n3. Disable power saving for WiFi: Device Manager > WiFi adapter > Properties > Power Management > uncheck 'Allow computer to turn off this device'\n4. Try switching from 5 GHz to 2.4 GHz band (more stable range)\n5. Submit a site survey request — 2nd floor Building B may have coverage gaps\n6. Use a wired ethernet connection as a temporary workaround",
        "severity": "medium",
        "tags": ["wifi", "network", "disconnect", "wireless"],
    },
    {
        "id": "TKT-009",
        "category": "security",
        "title": "Received Suspicious Phishing Email",
        "description": "I received an email claiming to be from IT asking me to click a link and verify my Microsoft credentials. The sender address is 'itsupport@company-secure.net' which looks wrong. I haven't clicked anything yet.",
        "resolution": "1. Do NOT click any links or download any attachments\n2. Do NOT reply or provide any credentials\n3. Forward the email as an attachment to phishing@company.com\n4. Report via Security Portal: https://security.company.com/report\n5. Delete from inbox and Deleted Items\n6. If you already clicked a link or entered credentials: disconnect from network immediately, call Security Hotline ext. 9111 (24/7), and change your password from a different device\n7. IT Security will investigate and may send a company-wide alert",
        "severity": "high",
        "tags": ["phishing", "security", "email", "credentials"],
    },
    {
        "id": "TKT-010",
        "category": "software",
        "title": "Computer Running Very Slowly",
        "description": "My computer has been extremely slow for the past week. Everything takes 30+ seconds to open. The fan runs constantly. Basic tasks like opening File Explorer or Word are painfully slow. My computer is about 3 years old.",
        "resolution": "1. Open Task Manager (Ctrl+Shift+Esc) > CPU/Memory tabs to identify high-usage processes\n2. Run Disk Cleanup: search 'Disk Cleanup' > C: drive > clean system files\n3. Check free disk space: C: drive needs at least 10% free; move files to OneDrive if low\n4. Run full malware scan: Windows Defender > Scan options > Full Scan\n5. Disable startup programs: Task Manager > Startup tab > disable unnecessary items\n6. Check for pending Windows Updates and restart\n7. If problem persists, IT can remotely diagnose or schedule a hardware refresh assessment",
        "severity": "medium",
        "tags": ["performance", "slow", "cpu", "memory"],
    },
    {
        "id": "TKT-011",
        "category": "account",
        "title": "Two-Factor Authentication App Codes Rejected",
        "description": "My Microsoft Authenticator codes are rejected when I log in. I recently got a new phone and set up Authenticator on it. My old phone still shows different codes from the old enrollment.",
        "resolution": "1. Use ONLY the new phone codes — multiple enrollments cause conflicts\n2. Ensure phone time is set to automatic: Settings > Date & Time > Set Automatically\n3. Tap the account in Authenticator and wait for a fresh code before entering it\n4. Use a backup code from your MFA setup email if available\n5. Manage MFA methods at https://aka.ms/mfasetup\n6. If completely locked out, call IT Service Desk for manual verification and MFA reset (ext. 5555)\n7. After reset, re-enroll only the new phone and remove old phone's enrollment",
        "severity": "high",
        "tags": ["mfa", "two-factor", "authenticator", "account"],
    },
    {
        "id": "TKT-012",
        "category": "software",
        "title": "Excel File Corrupted — Unreadable Content Error",
        "description": "I can't open an important Excel file. It says 'Excel found unreadable content'. After recovery some data is missing. I need this file for a client meeting tomorrow. I've been working on it for weeks.",
        "resolution": "1. Use Open and Repair: File > Open > Browse > select file > click dropdown arrow next to Open > 'Open and Repair'\n2. Check OneDrive/SharePoint version history: right-click file > Version History > restore a previous version\n3. Check Windows Previous Versions: right-click file > Properties > Previous Versions tab\n4. Try opening in Google Sheets or LibreOffice Calc as an alternate viewer\n5. Check for temp file: C:\\\\Users\\\\[you]\\\\AppData\\\\Local\\\\Microsoft\\\\Office\\\\UnsavedFiles\n6. Submit data recovery ticket immediately — IT has a 48-hour recovery window from backup",
        "severity": "critical",
        "tags": ["excel", "file-corruption", "data-recovery", "spreadsheet"],
    },
    {
        "id": "TKT-013",
        "category": "software",
        "title": "OneDrive Sync Stuck for Two Days",
        "description": "OneDrive shows a pending sync icon for 2 days. Files I saved are not appearing on my other devices or in shared folders colleagues access. I have about 5,000 files in OneDrive.",
        "resolution": "1. Check OneDrive icon in taskbar for specific error messages (hover for details)\n2. Pause then resume sync: right-click OneDrive icon > Pause syncing > 2 hours, then resume\n3. Reset OneDrive: Win+R > %localappdata%\\\\Microsoft\\\\OneDrive\\\\onedrive.exe /reset\n4. Check storage quota in OneDrive Settings — approaching 1 TB limit stalls sync\n5. Look for unsupported file names: files with / \\\\ : * ? chars will not sync\n6. Sign out and back in: OneDrive Settings > Account > Unlink this PC > sign in again\n7. Contact IT if admin policies may be blocking sync",
        "severity": "medium",
        "tags": ["onedrive", "sync", "cloud-storage", "files"],
    },
    {
        "id": "TKT-014",
        "category": "hardware",
        "title": "USB Device Not Recognized",
        "description": "When I plug in a USB drive or USB mouse, Windows says 'USB Device Not Recognized'. This happens with multiple devices in multiple ports. I need to transfer files from a USB drive with important client documents.",
        "resolution": "1. Try the USB device in a different port (test both USB-A and USB-C if available)\n2. Update USB drivers: Device Manager > Universal Serial Bus controllers > right-click each Unknown Device > Update driver\n3. Uninstall USB controllers and restart: Device Manager > USB Root Hub entries > Uninstall device > restart PC\n4. Run USB troubleshooter: Settings > System > Troubleshoot > USB\n5. Disable USB power management: Device Manager > USB controllers > Properties > Power Management > uncheck 'Allow the computer to turn off this device'\n6. Connect device directly to computer bypassing any hub or dock\n7. Test USB device on another computer to determine if device itself is faulty",
        "severity": "medium",
        "tags": ["usb", "hardware", "driver", "peripheral"],
    },
    {
        "id": "TKT-015",
        "category": "software",
        "title": "Chrome Browser Crashes with Aw Snap Error",
        "description": "Google Chrome crashes or freezes multiple times per day with an 'Aw, Snap!' error page. Happens most when many tabs are open or using internal web applications. Sometimes the whole browser closes.",
        "resolution": "1. Update Chrome: Chrome menu > Help > About Google Chrome > install any update\n2. Disable hardware acceleration: Settings > Advanced > System > disable 'Use hardware acceleration'\n3. Clear browsing data: Ctrl+Shift+Del > All time > clear all data types\n4. Disable extensions one by one: Settings > Extensions > to isolate the cause\n5. Check memory usage: Shift+Esc opens Chrome Task Manager — identify heavy tabs\n6. Reset Chrome: Settings > Advanced > Reset > Restore settings to defaults\n7. Add Chrome to antivirus exclusions if security software interferes",
        "severity": "low",
        "tags": ["chrome", "browser", "crash", "performance"],
    },
    {
        "id": "TKT-016",
        "category": "account",
        "title": "Software Installation Requires Admin Permission",
        "description": "I need to install Python and development tools for a new project. When I try to install I get 'You don't have permission to install software'. My manager has approved this and I have a project deadline next week.",
        "resolution": "1. Submit software approval request at IT Portal: https://it.company.com/software-request\n2. Include: software name, version, business justification, and your manager's approval email\n3. IT will review within 1-2 business days (standard) or 4 hours (urgent with justification)\n4. Check Microsoft Endpoint Manager / Company Portal first — Python and common dev tools are pre-approved\n5. For your deadline, mark the ticket as 'Urgent' and reference the project deadline date\n6. Alternative: request a developer VM with local admin rights for dev work",
        "severity": "medium",
        "tags": ["software-installation", "permissions", "admin", "python", "development"],
    },
    {
        "id": "TKT-017",
        "category": "network",
        "title": "Very Slow Internet Connection Affecting Video Calls",
        "description": "My internet is extremely slow today — about 2-3 Mbps when I normally get 100+ Mbps. Video calls are dropping and file uploads take forever. Started after lunch. Several people on my floor also reported slowness.",
        "resolution": "1. Run a speed test at speedtest.net and document the result with timestamp\n2. Run Windows Network Diagnostics: right-click network icon > Troubleshoot problems\n3. Flush and renew network: CMD as admin > ipconfig /flushdns > ipconfig /release > ipconfig /renew\n4. Temporarily disconnect VPN to test if VPN split-tunneling is the cause\n5. Check for bandwidth-heavy background processes: Task Manager > Performance > Resource Monitor > Network tab\n6. Report to IT with speed test result, floor/building, and time issue started\n7. For video calls in the meantime: disable camera to reduce bandwidth consumption",
        "severity": "medium",
        "tags": ["slow-network", "bandwidth", "internet", "video-call"],
    },
    {
        "id": "TKT-018",
        "category": "hardware",
        "title": "Blue Screen of Death — MEMORY_MANAGEMENT Error",
        "description": "My computer gets a blue screen with 'MEMORY_MANAGEMENT' or 'KERNEL_SECURITY_CHECK_FAILURE' several times per day. Crashes when running multiple applications. I've lost unsaved work twice already.",
        "resolution": "1. Photograph or note the exact STOP code and error message on the BSOD\n2. Check Windows Event Viewer: Win+X > Event Viewer > Windows Logs > System > look for critical errors\n3. Run Memory Diagnostic: Win+R > mdsched.exe > restart and test (takes 15-20 min)\n4. Run System File Check: CMD as admin > sfc /scannow > wait for completion\n5. Run DISM repair: CMD as admin > DISM /Online /Cleanup-Image /RestoreHealth\n6. Check recently installed drivers or updates that may correlate with crash start time\n7. If MEMORY_MANAGEMENT confirmed after RAM test, RAM module replacement may be needed — submit hardware ticket",
        "severity": "critical",
        "tags": ["bsod", "crash", "memory", "windows", "hardware"],
    },
    {
        "id": "TKT-019",
        "category": "software",
        "title": "Zoom Microphone Not Working in Meetings",
        "description": "People in Zoom meetings can't hear me even though my microphone shows it's picking up sound in Windows settings. I can hear others fine. My headset is a Jabra Evolve2 65. Very embarrassing in client calls.",
        "resolution": "1. In Zoom > Settings > Audio > explicitly select 'Jabra Evolve2 65' as microphone (do not use Default)\n2. Click 'Test Mic' in Zoom Audio Settings to confirm Zoom can access the device\n3. Check Windows privacy: Settings > Privacy > Microphone > ensure Zoom has permission\n4. Update Jabra firmware: download Jabra Direct from Company Portal > check for firmware updates\n5. Disconnect and reconnect the Jabra headset (try USB dongle in a different port)\n6. In Zoom Audio Settings: set Suppress Background Noise to 'Low' and test again\n7. Contact IT AV support if issue persists after firmware update",
        "severity": "medium",
        "tags": ["zoom", "audio", "microphone", "jabra", "meeting"],
    },
    {
        "id": "TKT-020",
        "category": "account",
        "title": "New Employee — Initial Access Setup Needed",
        "description": "I'm a new employee starting today. I need access to email, VPN, shared drives, and Jira. My manager is Sarah Johnson in Engineering. My employee ID is EMP-4521.",
        "resolution": "1. Check your company email (firstname.lastname@company.com) for a welcome email with a temporary password\n2. Set up MFA immediately at https://aka.ms/mfasetup — follow the New Employee MFA Guide attached to the welcome email\n3. Download the VPN client from IT Portal: https://it.company.com/vpn-download\n4. Shared drives are mapped automatically on first domain login — restart if not visible\n5. Jira access: ask your manager Sarah Johnson to submit an access request form on your behalf\n6. Complete mandatory IT security training within 7 days: https://training.company.com\n7. For any missing access after 2 business days, submit a ticket with your manager's name and approval",
        "severity": "medium",
        "tags": ["onboarding", "new-employee", "access", "setup"],
    },
]

KNOWLEDGE_BASE = [
    {
        "id": "KB-001",
        "category": "network",
        "title": "VPN Setup and Troubleshooting Guide",
        "content": """The company uses Cisco AnyConnect for VPN access. VPN is required for all internal systems when working remotely.

Installation:
- Download Cisco AnyConnect from IT Portal: https://it.company.com/vpn
- Server address: vpn.company.com
- Use Windows domain credentials in DOMAIN\\username format (e.g., CORP\\jsmith)
- MFA required: approve Microsoft Authenticator push notification or enter TOTP

Common Issues:
Authentication Failed:
1. Verify username format is DOMAIN\\username
2. Confirm MFA OTP is current (codes refresh every 30 seconds)
3. Clear VPN client cache: Settings > Advanced > Clear Credentials Cache
4. Check for account lockout — contact IT if locked

Connection Timeout:
1. Verify internet connection is stable
2. Try alternate gateway: vpn2.company.com
3. Temporarily disable firewall/antivirus to test
4. Contact IT if corporate firewall policy changed

Regional Gateways for Better Performance:
- US: vpn-us.company.com
- EU: vpn-eu.company.com
- APAC: vpn-apac.company.com

Split Tunneling:
- Default: only corporate traffic routes through VPN
- Full-tunnel access (for compliance roles): contact the security team""",
        "source": "IT Knowledge Base: VPN-Guide-v3.2, Section: Remote Access",
    },
    {
        "id": "KB-002",
        "category": "software",
        "title": "Microsoft Teams Troubleshooting Guide",
        "content": """Microsoft Teams is the primary collaboration and meeting tool across the company.

Cache Corruption (Most Common Crash Cause):
1. Fully quit Teams (check system tray — right-click > Quit)
2. Press Win+R > type %appdata%\\Microsoft\\Teams
3. Delete all contents of: Cache, blob_storage, databases, GPUCache, IndexedDB, Local Storage, tmp
4. Keep the 'backgrounds' folder if you have custom backgrounds saved
5. Restart Teams and sign in

Post-Windows Update Issues:
1. Clear cache per above procedure
2. Check Teams version: Profile picture > Check for updates
3. If Teams itself updated and broke: Help > Check for Updates (to force rollback path)
4. Contact IT to roll back to prior version if needed

Audio and Video in Meetings:
1. Settings > Devices: verify correct speaker, microphone, and camera selected
2. Use 'Make a test call' before important meetings
3. Echo/feedback: use headphones instead of laptop speakers
4. Background blur: More (…) > Video effects in a call

Performance Optimization:
- Disable GPU hardware acceleration: Settings > General > uncheck the option
- Close unused channel tabs to reduce memory footprint
- Teams can use 1-2 GB RAM; closing unneeded apps helps

Sign-in Issues:
- Enterprise SSO authenticates automatically on the corporate network
- If seeing personal account: click profile > Sign out > sign in with firstname.lastname@company.com""",
        "source": "IT Knowledge Base: Teams-Troubleshooting-v2.1, Section: Desktop Client",
    },
    {
        "id": "KB-003",
        "category": "software",
        "title": "Microsoft Outlook and Email Troubleshooting",
        "content": """Outlook connects to Microsoft Exchange Online (Microsoft 365). This guide covers common desktop client issues.

Email Not Syncing or Not Receiving:
1. Check Offline Mode: File menu > verify 'Work Offline' is NOT checked
2. Force sync: F9 or Send/Receive > Send/Receive All Folders
3. Check Focused Inbox: both Focused and Other tabs may contain emails
4. Verify Exchange connection: File > Account Settings > confirm status shows 'Connected'

Outlook Not Starting or Crashing:
1. Start in Safe Mode: Win+R > outlook.exe /safe > Enter
2. If stable in Safe Mode, a faulty add-in is the cause: File > Options > Add-ins > COM Add-ins > disable all
3. Repair Office: Control Panel > Programs > Microsoft 365 > Change > Online Repair

OST File Corruption (Disconnected/Grayed mailbox):
1. Close Outlook
2. Go to C:\\Users\\[username]\\AppData\\Local\\Microsoft\\Outlook
3. Rename .ost file to .ost.old
4. Restart Outlook — it creates a new .ost and re-downloads mail (may take time on large mailboxes)

Large Mailbox Performance:
- Archive old mail: File > Cleanup Tools > Archive
- Empty Deleted Items and Junk regularly
- Move large attachments to SharePoint or OneDrive and share the link instead

Search Index Rebuild:
1. File > Options > Search > Indexing Options > Rebuild
2. Takes 30-60 minutes; use Ctrl+F for inline search in the meantime""",
        "source": "IT Knowledge Base: Outlook-Guide-v4.0, Section: Email Client",
    },
    {
        "id": "KB-004",
        "category": "network",
        "title": "Network Connectivity and Shared Drive Access",
        "content": """Corporate network architecture and mapped drive procedures.

Network Infrastructure:
- Corporate subnet: 192.168.x.x
- Primary file server: \\\\fileserver01
- Secondary file server: \\\\fileserver02
- Primary DNS: 192.168.1.10 | Secondary DNS: 192.168.1.11

Standard Drive Mappings (deployed via Group Policy):
- S: \\ \\\\fileserver01\\shared (company-wide shared files)
- T: \\ \\\\fileserver01\\templates (document templates)
- H: \\ \\\\fileserver02\\home\\[username] (personal home drive)
- Department drives are mapped based on Active Directory group membership

Remapping Lost Drives:
1. File Explorer > This PC > Computer tab > Map Network Drive
2. Select the standard drive letter
3. Enter exact UNC path (e.g., \\\\\\\\fileserver01\\\\shared)
4. Check 'Reconnect at sign-in'
5. Use DOMAIN\\username credentials if prompted

Access Denied Errors:
- Correct path but Access Denied = missing AD group membership
- Manager submits access request at: https://it.company.com/access-request
- Processing time: 1 business day standard
- Include: employee name, exact UNC path, business justification, manager approval

Network Diagnostics:
- Ping gateway: CMD > ping 192.168.1.1
- Trace packet loss: pathping 192.168.1.1
- Report infrastructure issues with exact building and floor location""",
        "source": "IT Knowledge Base: Network-Access-Guide-v2.8, Section: File Services",
    },
    {
        "id": "KB-005",
        "category": "account",
        "title": "Password Policy and Self-Service Account Reset",
        "content": """Password requirements and account management for all corporate systems.

Password Requirements:
- Minimum 12 characters
- Must include: uppercase, lowercase, number, special character (!@#$%^&*)
- Cannot reuse last 10 passwords
- Expires every 90 days
- Account locks after 5 failed attempts; automatically unlocks after 30 minutes

Self-Service Password Reset (SSPR):
1. Go to https://passwordreset.microsoftonline.com
2. Enter your username: firstname.lastname@company.com
3. Verify identity via: authenticator app push, phone call, or security questions
4. Set a new password meeting all requirements
5. Log in immediately with new password

Self-Service Unlock (without password reset):
1. Go to https://sspr.company.com
2. Follow on-screen prompts to verify identity and unlock

IT-Assisted Unlock (for urgent situations):
- Call ext. 5555 (24/7 Service Desk)
- Required verification: employee ID + manager name + last 4 of employee SSN
- Mention 'urgent' if you have an imminent meeting or deadline

Password Best Practices:
- Use passphrases: 'BlueCoffee-Morning$2024'
- Store securely in LastPass (company-provided — install from Company Portal)
- Never share passwords with anyone, including IT staff
- Enable Windows Hello (biometric) for passwordless workstation login""",
        "source": "IT Knowledge Base: Security-Policy-v5.1, Section: Identity Management",
    },
    {
        "id": "KB-006",
        "category": "hardware",
        "title": "Hardware Troubleshooting and Replacement Guide",
        "content": """Procedures for diagnosing and replacing company hardware.

Supported Hardware:
- Laptops: Dell Latitude series, Lenovo ThinkPad series, MacBook Pro (design/dev)
- Monitors: Dell UltraSharp, HP EliteDisplay series
- Headsets: Jabra Evolve series, Plantronics Voyager series
- Docking stations: Dell WD22TB4, Lenovo ThinkPad Thunderbolt 4 Dock

Battery Issues:
- Threshold for replacement: battery health below 80%
- Check health: CMD as admin > powercfg /batteryreport > open generated HTML report
- Submit replacement request: IT Portal > Hardware > Battery Replacement
- Turnaround: 2-3 business days standard, same day for critical roles

External Display Issues:
- No signal: try different cable, port, and if possible a different monitor
- Resolution/refresh issues: right-click desktop > Display Settings > verify correct resolution
- Multiple monitors: press Win+P to cycle display modes

Hardware Refresh Policy:
- Standard cycle: 4 years from purchase date
- Early refresh: confirmed hardware failure via diagnostic
- Check refresh date: IT Portal > My Devices

Loaner Equipment:
- Available when critical repairs exceed 24 hours
- Request: IT Portal > Hardware > Loaner Request
- Typical next-business-day delivery at your location""",
        "source": "IT Knowledge Base: Hardware-Guide-v3.5, Section: End User Equipment",
    },
    {
        "id": "KB-007",
        "category": "account",
        "title": "Software Installation and License Management Policy",
        "content": """How to install software and request licenses on company devices.

Pre-Approved Software (available in Company Portal / Microsoft Endpoint Manager):
- Microsoft 365 (Word, Excel, PowerPoint, Teams, Outlook, OneNote)
- Google Chrome, Mozilla Firefox
- Adobe Acrobat Reader
- 7-Zip, Notepad++, VS Code
- Zoom, WebEx
- Python 3.x, Git (developer workstations)
- Jabra Direct, Plantronics Hub (headset firmware tools)

Software Request Process:
1. Check Company Portal first — many tools are already available
2. If not listed: IT Portal > Software Request > New Request
3. Provide: software name, version number, vendor URL, license cost, business justification
4. Manager must approve in the portal before IT reviews
5. Review SLA: 2 business days standard / 4 hours urgent (justify urgency in ticket)

Developer Workstations:
- Developers have elevated permissions for pre-approved dev tools
- Package managers (pip, npm, brew) permitted
- Docker and virtualization pre-approved for developer role
- Any tool with inbound network capabilities requires IT Security review

Prohibited Software:
- Personal software on company devices
- Unlicensed or pirated software
- Peer-to-peer file sharing applications
- Unauthorized remote access tools (TeamViewer personal, AnyDesk without IT approval)""",
        "source": "IT Knowledge Base: Software-Policy-v2.4, Section: Software Management",
    },
    {
        "id": "KB-008",
        "category": "account",
        "title": "Multi-Factor Authentication (MFA) Setup and Management",
        "content": """MFA is mandatory for all corporate accounts. This guide covers setup, maintenance, and recovery.

Supported MFA Methods (ranked by security):
1. FIDO2 Hardware Key (YubiKey) — most secure, phishing-resistant
2. Microsoft Authenticator push notification — recommended for most users
3. Microsoft Authenticator TOTP code — fallback if push unavailable
4. SMS text message — least preferred (SIM-swap risk)

Initial Setup:
1. Download Microsoft Authenticator from App Store or Google Play
2. Go to https://aka.ms/mfasetup
3. Select 'Add sign-in method' > 'Authenticator app'
4. Scan QR code displayed on screen
5. Approve the test verification
6. Save backup codes in LastPass or IT Portal

Setting Up MFA After Getting a New Phone:
1. Do NOT remove old phone from MFA yet
2. Sign in at https://aka.ms/mfasetup using the old phone to approve
3. Add new phone as an additional method
4. Test that new phone codes work
5. Remove old phone's enrollment from the same settings page

OTP Codes Being Rejected:
- Root cause is almost always clock drift on the phone
- Fix: Settings > Date & Time > enable 'Set time automatically' and 'Set time zone automatically'
- Codes are valid for 30 seconds; enter immediately after they appear

Lost Phone or Emergency Access:
- Call IT Security Hotline: ext. 9111 (available 24/7)
- Provide: employee ID, manager name, and one additional identity factor
- Receive a temporary access code valid for 24 hours while you re-enroll MFA""",
        "source": "IT Knowledge Base: MFA-Guide-v4.2, Section: Authentication",
    },
    {
        "id": "KB-009",
        "category": "security",
        "title": "Security Incident Response Procedures",
        "content": """How to identify and respond to security incidents. When in doubt, report — it is always better to investigate a false alarm than to miss a real incident.

Incident Types:
- Phishing email received (even if not acted on)
- Clicked a phishing link or entered credentials on a suspicious site
- Suspected malware or ransomware on device
- Unauthorized access to account detected
- Lost or stolen corporate device
- Discovered sensitive data exposure or accidental sharing

Response by Incident Type:

Phishing email — not clicked:
1. Forward as attachment to phishing@company.com
2. Report at https://security.company.com/report
3. Delete from inbox and Deleted Items folder

Phishing email — link clicked or credentials entered:
1. Stop using the device immediately
2. Disconnect from network (unplug cable, disable WiFi, disable cellular)
3. Call Security Hotline: ext. 9111 (24/7) — do NOT wait
4. From a clean device, change your password and revoke active sessions
5. IT Security will perform forensic triage

Lost or stolen device:
1. Call IT Security: ext. 9111 immediately
2. IT will trigger remote wipe via Microsoft Intune
3. File a police report if theft suspected
4. Your data synced to Exchange/OneDrive is safe and accessible on a new device

Severity and Response Times:
- Critical (active breach, ransomware, lost device): 15-minute response, 24/7
- High (credentials compromised): 1-hour response
- Medium (phishing received): 4-hour response during business hours
- Low (suspicious but benign email): next business day""",
        "source": "IT Knowledge Base: Security-Incident-Response-v6.0, Section: User Procedures",
    },
    {
        "id": "KB-010",
        "category": "software",
        "title": "OneDrive and Cloud Storage Guide",
        "content": """OneDrive is the primary cloud storage platform. Each user has 1 TB allocated.

OneDrive Status Icons:
- Blue cloud icon: file exists online only (Files On-Demand — not downloaded locally)
- Green checkmark: file synced locally
- Sync arrows: file currently syncing
- Red X: sync error (hover icon for specific reason)

Resolving Common Sync Errors:
- 'Deleted locally': restore from OneDrive Recycle Bin at onedrive.com
- 'File path too long': Windows maximum path length is 260 characters; shorten folder names
- 'Filename not supported': remove characters / \\ : * ? " < > | from the file name
- 'Storage full': empty Recycle Bin at onedrive.com or delete large files

Full Reset Procedure:
1. Right-click OneDrive icon > Settings > Account > Unlink this PC
2. Move local OneDrive folder as a backup
3. Restart OneDrive and sign back in
4. Configure sync settings from scratch

Version History (file recovery):
- Every file retains 180 days of version history
- Right-click file > Version History > click Restore on any version
- Also useful for recovering from accidental edits or ransomware encryption

Sharing Best Practices:
- Internal sharing: share directly with firstname.lastname@company.com
- External sharing: requires manager approval on first use
- Use 'Specific people' link type — avoid 'Anyone with the link'
- Set expiration dates on all external links (policy maximum: 30 days)

OneDrive Known Folder Backup:
- Desktop, Documents, and Pictures are automatically backed up to OneDrive
- Verify: right-click OneDrive icon > Settings > Backup""",
        "source": "IT Knowledge Base: OneDrive-Guide-v3.1, Section: Cloud Storage",
    },
    {
        "id": "KB-011",
        "category": "network",
        "title": "Printer Setup and Network Printing Guide",
        "content": """Network printing is managed via print servers. All corporate printers require corporate network or VPN access.

Adding a Network Printer — Recommended Method (IT Portal):
1. Go to IT Portal > Services > Print Services
2. Search for your floor and building
3. Click 'Add to My Computer' — the printer deploys automatically

Adding a Network Printer — Manual Method:
1. Settings > Bluetooth & devices > Printers & scanners > Add a printer or scanner
2. Click 'The printer I want isn't listed'
3. Select 'Select a shared printer by name'
4. Enter: \\\\printserver01\\[PrinterName] (exact name from IT Portal)

Common Printer Issues:

Printer not found in list:
- Confirm you are on corporate network or VPN (not guest WiFi)
- Re-add via IT Portal; IT can also push the printer remotely

Printer shows as Offline:
1. Check printer: power, paper loaded, no blinking error lights
2. Right-click printer in Windows > See what's printing > Printer menu > Use Printer Online
3. Restart Print Spooler: Services.msc > Print Spooler > Restart

Print jobs stuck in queue:
1. Open print queue, select all jobs, cancel
2. If jobs won't cancel: open Services.msc > Print Spooler > Stop, manually delete files in C:\\Windows\\System32\\spool\\PRINTERS, then Start the service again

Secure Print (PIN Release):
- Available on HP and Ricoh MFPs
- Hold print job until you are at the printer, then enter your PIN
- Prevents sensitive documents from sitting unattended in output tray""",
        "source": "IT Knowledge Base: Print-Services-Guide-v2.0, Section: Printing",
    },
    {
        "id": "KB-012",
        "category": "network",
        "title": "Remote Work Security Best Practices",
        "content": """Security requirements and recommendations for employees working outside the office.

Mandatory Security Measures:
1. VPN: always connect to VPN before accessing internal resources
2. BitLocker encryption: enabled by default on company devices — verify at Control Panel > BitLocker
3. Screen lock: auto-lock set to 5 minutes maximum (enforced via policy)
4. MFA: always enabled; never disable for convenience
5. OS updates: install within 7 days of release (Windows Update set to notify)

Home Network Security:
- Use WPA3 or WPA2 encryption; never work on open/public WiFi without VPN
- Keep home router firmware updated
- Isolate work device on a separate VLAN or guest network from smart home devices
- Avoid using public USB charging stations (juice jacking risk)

Physical Security:
- Lock workstation screen when stepping away (Win+L)
- Use a privacy screen filter in coffee shops or co-working spaces
- Never leave laptop visible in a parked car
- Use a cable lock when working in shared spaces

Data Handling:
- Save work to OneDrive, not only to the local desktop
- Do not use personal cloud services (Google Drive, Dropbox) for company data
- Sensitive documents: use SharePoint with appropriate permissions, not personal OneDrive
- Shred any printed documents containing company or client data

Contacting IT Remotely:
- Service Desk: ext. 5555 or helpdesk@company.com
- Security incidents: ext. 9111 (24/7)
- Remote support sessions: IT will initiate via Microsoft Quick Assist — never accept from unknown callers""",
        "source": "IT Knowledge Base: Remote-Work-Security-v3.8, Section: Remote Work Policy",
    },
    {
        "id": "KB-013",
        "category": "hardware",
        "title": "Computer Performance Optimization Guide",
        "content": """Diagnosing and resolving slow computer performance.

Quick Performance Assessment:
- Task Manager (Ctrl+Shift+Esc) > Performance tab: check CPU, Memory, Disk, and Network
- If any resource is consistently >90%, that is the bottleneck

Disk Space Management:
- Minimum recommended free space: 15% of total drive capacity
- Run Disk Cleanup: Win+S > 'Disk Cleanup' > select C: > 'Clean up system files'
- Move large files to OneDrive (right-click folder > Free up space)
- Enable Storage Sense: Settings > System > Storage > on

Memory (RAM) Issues:
- Check RAM usage in Task Manager > Memory
- Close unused browser tabs and applications
- Disable startup programs: Task Manager > Startup tab > disable non-essential items
- If consistently >90% RAM: request memory upgrade through IT Portal > Hardware Request

CPU Performance:
- Set Power Plan to 'High Performance' for demanding tasks: Settings > Power & Sleep > Additional power settings
- Sort Task Manager by CPU to find runaway processes
- Malware is a common cause of sudden sustained high CPU — run a full Windows Defender scan
- Overheating throttles CPU: blow out vents with compressed air, use on a hard flat surface

Storage Performance (SSD vs HDD):
- SSDs: optimize (do not defragment): Defragment and Optimize Drives > Optimize
- HDDs: defragment monthly
- Run disk error check: CMD as admin > chkdsk C: /f /r (requires restart, takes 30-60 min)

When to Escalate to IT:
- After completing the above steps, if performance is still poor
- If device is 3+ years old and memory/storage cannot be upgraded
- IT can perform remote diagnostics or initiate an early hardware refresh""",
        "source": "IT Knowledge Base: Performance-Guide-v2.6, Section: Optimization",
    },
    {
        "id": "KB-014",
        "category": "software",
        "title": "Video Conferencing Troubleshooting Guide",
        "content": """Zoom, Microsoft Teams, and WebEx audio and video troubleshooting.

Before Every Meeting — Quick Pre-Check:
- Use the 'Test audio' / 'Make a test call' feature available in all platforms
- Verify correct microphone and speaker are selected in the application settings (not just Windows)

Microphone Not Working:

Step 1 — Windows permission check:
Settings > Privacy & Security > Microphone > ensure the app (Zoom/Teams) is allowed

Step 2 — Application device selection:
Always select the specific device name (e.g., 'Jabra Evolve2 65') rather than 'Default Device' or 'Communications Device', which can route audio unexpectedly

Step 3 — Driver and firmware update:
Update the device driver in Device Manager; for Jabra/Plantronics/Bose: install the vendor app from Company Portal and run a firmware update

Step 4 — Conflicting apps:
Close other applications that may hold exclusive control of the microphone (another meeting app, voice recorder, browser with mic permissions)

Echo and Audio Feedback:
- Use headphones rather than laptop speakers during calls
- Mute yourself when not actively speaking in large meetings
- Disable 'Original Sound' mode in Zoom if accidentally enabled (it disables noise cancellation)

Camera Issues:
- Only one app can use the camera at a time — close all others
- Check privacy: Settings > Privacy & Security > Camera > app access enabled
- Update camera driver in Device Manager

Bandwidth Optimization for Poor Connections:
- Disable HD video in Zoom: Settings > Video > uncheck 'HD'
- Turn off virtual backgrounds (GPU-intensive)
- Disable Teams video effects and Together mode when bandwidth is limited""",
        "source": "IT Knowledge Base: Video-Conferencing-v2.3, Section: Meetings",
    },
    {
        "id": "KB-015",
        "category": "software",
        "title": "Data Backup and File Recovery Procedures",
        "content": """Company backup coverage and step-by-step recovery instructions.

What Is Automatically Backed Up:
- Email (Exchange Online): 30-day deleted item retention; 14-year litigation hold
- OneDrive files: 180-day version history + Recycle Bin
- SharePoint sites: 180-day version history
- File servers (H: S: T: drives): nightly incremental backup, 30-day retention
- Local device files saved ONLY to the desktop or local drive: NOT backed up — use OneDrive

Recovering Deleted Files from OneDrive / SharePoint:
1. Go to onedrive.com or the SharePoint site
2. Click 'Recycle bin' in the left navigation
3. Select the file(s) > Restore
4. For older versions: right-click the file > Version History > click Restore next to the desired version

Recovering Files from Network Drives (H: S: T:):
1. Right-click the folder that contained the file > Restore previous versions
2. Select the version dated before the file was deleted
3. Copy the file out of that snapshot
4. OR submit an IT ticket with: exact file path, file name, and last known good date (IT can restore within 30-day window)

Recovering Deleted Emails:
1. In Outlook: go to Deleted Items folder > Home > Recover Deleted Items
2. Select messages > Restore
3. For items purged from Deleted Items: IT can recover up to 30 days back

Ransomware Recovery Process:
1. Isolate device immediately (unplug network cable, disable WiFi)
2. Do NOT pay the ransom; call IT Security ext. 9111
3. IT will restore files from the last clean backup
4. Recovery time objective: 4-8 hours for critical systems; individual files typically within 2 hours

Prevention Best Practices:
- Enable AutoSave in Office apps (File > Options > Save > AutoSave)
- Save to OneDrive Desktop/Documents (automatically synced)
- Never store project files exclusively on the local C: drive""",
        "source": "IT Knowledge Base: Backup-Recovery-v4.1, Section: Data Protection",
    },
]
