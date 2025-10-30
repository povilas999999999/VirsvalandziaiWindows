# 🏠 Overtime Tracker - Windows 11 Setup Guide

## 📋 **Apžvalga:**

**Backend:** Railway (https://overtime-tracker-backend-production-3364.up.railway.app) ✅  
**Frontend:** Jūsų Windows 11 serveris  
**Database:** MongoDB Atlas ✅  
**Mobile:** iPhone per Expo Go

---

## 🔧 **Reikalavimai:**

### **1. Node.js (BŪTINA!)**

**Parsisiųskite ir instaliuokite:**
- Eikite į: https://nodejs.org/
- Parsisiųskite **LTS** versiją (rekomenduojama)
- Paleiskite installer
- Palikite default nustatymus
- **Restartuokite kompiuterį po instaliacijos!**

**Patikrinkite ar įdiegta:**
```cmd
node --version
npm --version
```

Turėtų parodyti versijas (pvz., v20.x.x).

---

## 📁 **Frontend Folder Struktūra:**

```
overtime-tracker-windows/
├── frontend/
│   ├── app/                      # React Native screens
│   │   ├── _layout.tsx
│   │   ├── index.tsx
│   │   ├── camera.tsx
│   │   ├── settings.tsx
│   │   ├── schedule.tsx
│   │   └── history.tsx
│   ├── node_modules/             # (bus sukurta po npm install)
│   ├── package.json
│   ├── app.json
│   ├── .env                      # (bus sukurta po create_env.bat)
│   ├── install_dependencies.bat  # ✅ JUMS SUKURTAS
│   ├── create_env.bat            # ✅ JUMS SUKURTAS
│   └── start_server.bat          # ✅ JUMS SUKURTAS
└── README.md
```

---

## 🚀 **Setup Žingsniai:**

### **1️⃣ Nukopijuokite Frontend Folderį**

**Nukopijuokite visą `/app/frontend/` folderį į savo Windows serverį:**

```
C:\overtime-tracker\frontend\
```

Arba bet kurį kitą folderį, kurį pasirinksite.

---

### **2️⃣ Atidarykite Command Prompt (CMD)**

**Windows + R** → Įrašykite `cmd` → Enter

**Eikite į frontend folderį:**
```cmd
cd C:\overtime-tracker\frontend
```

---

### **3️⃣ Paleiskite Setup Scripts Eilės Tvarka:**

#### **A) Install Dependencies:**
```cmd
install_dependencies.bat
```

**Kas įvyks:**
- ✅ Patikrins ar Node.js įdiegtas
- ✅ Įdiegs visus npm packages (gali užtrukti 2-5 min)
- ✅ Sukurs `node_modules/` folderį

**Jei klaida:** Įsitikinkite, kad Node.js įdiegtas ir restartuotas kompiuteris.

---

#### **B) Create Environment File:**
```cmd
create_env.bat
```

**Kas įvyks:**
- ✅ Sukurs `.env` failą
- ✅ Nustatys Railway backend URL
- ✅ Paruošia Expo konfigūraciją

**Sukurtas `.env` failas:**
```
EXPO_PUBLIC_BACKEND_URL=https://overtime-tracker-backend-production-3364.up.railway.app
EXPO_USE_FAST_RESOLVER=1
```

---

#### **C) Start Server:**
```cmd
start_server.bat
```

**Kas įvyks:**
- ✅ Paleis Expo development serverį
- ✅ Sukurs ngrok tunnel (kad iPhone galėtų prisijungti)
- ✅ Parodys **QR kodą** terminale

**SVARBU:**
- **Neuždarykite CMD lango!** Serveris turi veikti nuolat.
- Jei uždarote - iPhone nebegalės prisijungti.

---

### **4️⃣ Prijunkite iPhone:**

#### **A) Parsisiųskite Expo Go:**
- iPhone App Store → Ieškokite **"Expo Go"**
- Parsisiųskite ir instaliuokite

#### **B) Nuskaitykite QR Kodą:**
1. Atidarykite **Expo Go** aplikaciją iPhone
2. Spauskite **"Scan QR Code"**
3. Nuskaitykite QR kodą iš CMD lango (Windows)

**Arba rankinis būdas:**
- Expo Go → **"Enter URL manually"**
- Įveskite URL, kurį matote CMD lange (prasideda `exp://...`)

---

## 🔥 **Firewall Nustatymai (JEI REIKIA):**

Jei iPhone negali prisijungti, gali būti Windows Firewall blokuoja.

### **Leisti Expo Pro Firewall:**

1. **Windows Search** → `firewall`
2. **"Windows Defender Firewall with Advanced Security"**
3. **Inbound Rules** → **New Rule**
4. **Program** → Pasirinkite Node.js (`C:\Program Files\nodejs\node.exe`)
5. **Allow the connection**
6. **Next** → **Next** → **Finish**

Arba **paprastas būdas:**
```cmd
netsh advfirewall firewall add rule name="Expo Server" dir=in action=allow program="C:\Program Files\nodejs\node.exe" enable=yes
```

---

## 📱 **Kaip Naudotis:**

### **Kasdien Paleidžiant:**

1. **Atidarykite CMD** → `cd C:\overtime-tracker\frontend`
2. **Paleiskite:** `start_server.bat`
3. **Palaukite** kol pasirodys QR kodas
4. **iPhone:** Atidarykite Expo Go → Nuskaitykite QR

### **Sustabdyti Serverį:**
- CMD lange: **Ctrl + C**
- Uždaryti CMD langą

---

## 🛠️ **Troubleshooting:**

### **1. "Node.js is not installed"**
- Parsisiųskite: https://nodejs.org/
- Instaliuokite LTS versiją
- **Restartuokite Windows!**
- Bandykite iš naujo

### **2. "npm ERR! network"**
- Pabandykite iš naujo: `install_dependencies.bat`
- Jei nepavyksta, bandykite su VPN

### **3. QR kodas neatsiranda**
- Pabandykite: `npx expo start --tunnel --clear`
- Arba naudokite LAN: `npx expo start`

### **4. iPhone negali prisijungti**
- Patikrinkite ar Windows Firewall neleidžia
- Įsitikinkite, kad iPhone ir Windows tame pačiame WiFi (jei naudojate LAN)
- Jei naudojate tunnel (`--tunnel`), WiFi nesvarbu

### **5. "Cannot connect to backend"**
- Patikrinkite ar Railway backend veikia:
  ```
  https://overtime-tracker-backend-production-3364.up.railway.app/api/
  ```
- Turėtų grąžinti: `{"message": "Overtime Tracking API"}`

---

## 📝 **Papildomi Patarimai:**

### **Serverio Paleidimas Automatiškai (OPTIONAL):**

**Sukurkite Windows Task Scheduler Task:**

1. **Task Scheduler** → **Create Basic Task**
2. **Name:** "Overtime Tracker"
3. **Trigger:** "When I log on"
4. **Action:** "Start a program"
5. **Program:** `C:\overtime-tracker\frontend\start_server.bat`
6. **Finish**

Dabar serveris startuos automatiškai, kai paleisite Windows!

---

### **Expo Account (Optional):**

Jei norite save'inti projekto state:

1. **Sukurkite Expo account:** https://expo.dev/signup
2. **Login CMD:**
   ```cmd
   npx expo login
   ```
3. **Publish project:**
   ```cmd
   npx expo publish
   ```

---

## 🎯 **Greitieji Patarimai:**

✅ **Backend Railway:** Nereikia nieko daryti - veikia automatiškai  
✅ **Frontend Windows:** Paleiskite `start_server.bat` kai naudojate  
✅ **iPhone:** Nuskaitykite QR kodą Expo Go aplikacijoje  
✅ **Internet:** Tunnel veikia per bet kokį internetą (neturi būti tas pats WiFi)  

---

## 📧 **Support:**

Jei kyla problemų:
1. Patikrinkite Railway logs (ar backend veikia)
2. Patikrinkite CMD logs (ar frontend veikia)
3. Patikrinkite iPhone Expo Go logs

---

**Sukūrimo data:** 2025-01-28  
**Backend:** Railway (europe-west4) ✅  
**Database:** MongoDB Atlas ✅  
**Frontend:** Windows 11 Server (jūsų) ✅
