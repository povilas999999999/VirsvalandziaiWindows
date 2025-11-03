# 📦 WINDOWS DEPLOYMENT - SUKURTI FAILAI

## ✅ KAS BUVO PADARYTA

Viršvalandžių tracking aplikacija pritaikyta veikti **vietiniame Windows 11 kompiuteryje**.

---

## 📁 SUKURTI FAILAI

### **Backend (Python FastAPI)**

1. **`backend/.env`**
   - MongoDB Atlas connection string
   - Gmail SMTP credentials (pauliusbosas.nvc@gmail.com)
   - Backend port (8001)

2. **`backend/install_dependencies.bat`**
   - Python bibliotekų įdiegimui
   - Paleidžiamas **vieną kartą** prieš pirmą paleidimą

3. **`backend/start_backend.bat`**
   - Backend serverio paleidimui
   - Paleidžiamas **kiekvieną kartą** kai norite naudoti aplikaciją

### **Frontend (Expo React Native)**

4. **`frontend/.env`**
   - `EXPO_OFFLINE=1` (išsprendžia fetch klaidą)
   - `EXPO_PUBLIC_BACKEND_URL` (backend API URL)

5. **`frontend/install_dependencies.bat`**
   - npm paketų įdiegimui
   - Paleidžiamas **vieną kartą** prieš pirmą paleidimą

6. **`frontend/start_frontend.bat`**
   - Expo su tunnel paleidimui
   - Paleidžiamas **kiekvieną kartą** kai norite naudoti aplikaciją
   - Generuoja QR kodą telefono prijungimui

### **Root Directory**

7. **`start_all.bat`**
   - Paleidžia ir backend, ir frontend **vienu mygtuku**
   - Atidaro du atskirus Command Prompt langus

### **Dokumentacija**

8. **`WINDOWS_SETUP_LT.md`**
   - Pilna setup instrukcija lietuvių kalba
   - Python/Node.js įdiegimas
   - Problemų sprendimas
   - Kasdienio naudojimo workflow

9. **`GREITAS_STARTAS_WINDOWS.md`**
   - 5 minučių greitas startas
   - Trumpa instrukcija pirmam paleidimui

10. **`WINDOWS_DEPLOYMENT_SUMMARY.md`** (šis failas)
    - Visi sukurti failai
    - Architektūros aprašymas

---

## 🏗️ ARCHITEKTŪRA

```
┌─────────────────────────────────────────────────┐
│  Windows 11 Kompiuteris (C:\VirsvalandziaiWindows)  │
├─────────────────────────────────────────────────┤
│                                                 │
│  Backend (FastAPI - Port 8001)                  │
│  ├─ Python 3.9+                                 │
│  ├─ MongoDB Atlas (Cloud)                       │
│  └─ Gmail SMTP                                  │
│                                                 │
│  Frontend (Expo Metro Bundler)                  │
│  ├─ Node.js 18+                                 │
│  ├─ React Native                                │
│  └─ Expo Tunnel (ngrok)                         │
│                                                 │
└─────────────────────────────────────────────────┘
                    │
                    │ QR Code (Expo Go)
                    ▼
            ┌──────────────┐
            │   iPhone     │
            │  (Expo Go)   │
            └──────────────┘
```

### **Tinklo Architektūra:**

**Skirtingi Tinklai (su Tunnel):**
```
iPhone (4G/LTE) 
    ↓
Expo Tunnel (ngrok)
    ↓
Windows Kompiuteris (WiFi)
    ↓
Backend (localhost:8001)
    ↓
MongoDB Atlas (Cloud)
```

**Tas pats WiFi (be Tunnel):**
```
iPhone (WiFi 192.168.x.x)
    ↓
Windows Kompiuteris (WiFi 192.168.x.y:8001)
    ↓
Backend (localhost:8001)
    ↓
MongoDB Atlas (Cloud)
```

---

## 🚀 KAIP NAUDOTI

### **Pirmas Paleidimas:**

1. Įdiegti Python 3.9+ ir Node.js 18+
2. Parsisiųsti projektą į `C:\VirsvalandziaiWindows\`
3. Backend setup:
   ```batch
   cd C:\VirsvalandziaiWindows\backend
   install_dependencies.bat
   ```
4. Frontend setup:
   ```batch
   cd C:\VirsvalandziaiWindows\frontend
   install_dependencies.bat
   ```

### **Kasdieninis Naudojimas:**

**Metodas 1: Viskas viename (Rekomenduojama)**
```batch
cd C:\VirsvalandziaiWindows
start_all.bat
```

**Metodas 2: Atskirai**

Backend:
```batch
cd C:\VirsvalandziaiWindows\backend
start_backend.bat
```

Frontend (naujame lange):
```batch
cd C:\VirsvalandziaiWindows\frontend
start_frontend.bat
```

**Telefone:**
1. Atidarykite Expo Go aplikaciją
2. Nuskanuokite QR kodą iš terminalo
3. Aplikacija įsikraus (~30-60 sek)

---

## 🔧 KONFIGŪRACIJA

### **Backend (.env):**
```env
MONGO_URL=mongodb+srv://overtimeapp:Paulius999...
SENDER_EMAIL=pauliusbosas.nvc@gmail.com
SENDER_PASSWORD=afsgfbwuirqgyafg
PORT=8001
```

### **Frontend (.env):**
```env
EXPO_OFFLINE=1
EXPO_USE_FAST_RESOLVER=1
EXPO_PUBLIC_BACKEND_URL=http://localhost:8001
```

**Pastaba:** `EXPO_PUBLIC_BACKEND_URL` automatiškai veikia per tunnel. Jei naudojate tą patį WiFi, pakeiskite į kompiuterio IP (pvz: `http://192.168.1.100:8001`)

---

## 📋 REQUIREMENTS

### **Programinė įranga kompiuteryje:**
- ✅ **Python 3.9+** - https://www.python.org/downloads/
- ✅ **Node.js 18+** - https://nodejs.org/
- ✅ **Git** (optional) - https://git-scm.com/downloads/

### **Programinė įranga telefone:**
- ✅ **Expo Go** - App Store
- ✅ Internet ryšys (WiFi arba 4G)

### **Cloud Services:**
- ✅ MongoDB Atlas (jau sukonfigūruota)
- ✅ Gmail SMTP (jau sukonfigūruota)

---

## 🐛 PROBLEMŲ SPRENDIMAS

### **Backend nepasileidžia:**
- Patikrinkite Python įdiegimą: `python --version`
- Patikrinkite MongoDB URL `backend/.env` faile
- Patikrinkite ar port 8001 neužimtas

### **Frontend nepasileidžia:**
- Patikrinkite Node.js įdiegimą: `node --version`
- Ištrinkite `node_modules` ir bandykite iš naujo
- Jau išspręsta "fetch failed" klaida su `EXPO_OFFLINE=1`

### **Telefonas neprisijungia:**
- Patikrinkite ar backend veikia (http://localhost:8001/docs)
- Patikrinkite ar frontend sukūrė QR kodą
- Pabandykite perkrauti Expo Go aplikaciją
- Patikrinkite ar turite interneto ryšį

### **API klaidos telefone:**
- Patikrinkite `frontend/.env` - ar `EXPO_PUBLIC_BACKEND_URL` teisingas
- Jei skirtingi tinklai - turi veikti per tunnel automatiškai
- Jei tas pats WiFi - pakeiskite į kompiuterio IP adresą

---

## 📞 PAGALBA

Pilna instrukcija: **WINDOWS_SETUP_LT.md**
Greitas startas: **GREITAS_STARTAS_WINDOWS.md**

Jei kilo klausimų - susisiekite!

---

## ✅ FUNKCIJOS

Aplikacijoje veikia:
- ✅ GPS location tracking
- ✅ Darbo sesijų pradžia/pabaiga
- ✅ Nuotraukų darymas
- ✅ Email siuntimas su nuotraukomis
- ✅ Darbo grafikų įkėlimas (CSV/TXT)
- ✅ Viršvalandžių skaičiavimas
- ✅ Istorijos peržiūra
- ✅ Nustatymų valdymas
- ✅ Lietuvos laiko zona (Europe/Vilnius)

---

**Sukurta: 2025-11-03**
**Versija: Windows Local Deployment v1.0**
