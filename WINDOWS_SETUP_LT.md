# 🪟 VIRŠVALANDŽIŲ APP - WINDOWS SETUP INSTRUKCIJA

## 📋 KAS REIKALINGA

### 1. **Programinė įranga kompiuteryje:**
- ✅ **Python 3.9+** - https://www.python.org/downloads/
  - Instaliuojant pažymėti "Add Python to PATH"
- ✅ **Node.js 18+** - https://nodejs.org/
  - Rekomenduojama LTS versija
- ✅ **Git** (optional) - https://git-scm.com/downloads/

### 2. **Programinė įranga telefone (iPhone):**
- ✅ **Expo Go** - parsisiųsti iš App Store
  - https://apps.apple.com/app/expo-go/id982107779

---

## 🚀 PIRMINIS SETUP

### **ŽINGSNIS 1: Parsisiųsti projektą**

Atsisiųskite projektą į `C:\VirsvalandziaiWindows\`

### **ŽINGSNIS 2: Backend Setup**

```batch
cd C:\VirsvalandziaiWindows\backend
```

#### 2.1. Įdiegti Python bibliotekas:
```batch
install_dependencies.bat
```

#### 2.2. Patikrinti `.env` failą:
Atidarykite `backend\.env` ir patikrinkite nustatymus:
```env
DB_NAME=overtime_tracker
MONGO_URL=mongodb+srv://...
EMAIL_USER=pauliusbosas.nvc@gmail.com
EMAIL_PASSWORD=afsgfbwuirqgyafg
```

#### 2.3. Paleisti backend serverį:
```batch
start_backend.bat
```

✅ **Turėtumėte pamatyti:**
```
Backend URL: http://localhost:8001
API Documentation: http://localhost:8001/docs
```

⚠️ **SVARBU:** Palikite šį langą atidarytą! Backend turi veikti fone.

---

### **ŽINGSNIS 3: Frontend Setup**

Atidarykite **NAUJĄ** Command Prompt langą:

```batch
cd C:\VirsvalandziaiWindows\frontend
```

#### 3.1. Įdiegti npm paketus:
```batch
install_dependencies.bat
```

#### 3.2. Atnaujinti `.env` failą:

Atidarykite `frontend\.env`:

**JEI TELEFONAS IR KOMPIUTERIS TAME PAČIAME WiFi:**
```env
EXPO_PUBLIC_BACKEND_URL=http://192.168.X.X:8001
```
*(Pakeiskite 192.168.X.X savo kompiuterio vietiniu IP adresu)*

**Kaip sužinoti savo IP:**
```batch
ipconfig
```
Ieškokite "IPv4 Address" eilutės.

**JEI SKIRTINGI TINKLAI (naudojate tunnel):**
```env
EXPO_PUBLIC_BACKEND_URL=http://localhost:8001
```
*(Kol kas palikite localhost, vėliau naudosime ngrok)*

#### 3.3. Paleisti frontend:
```batch
start_frontend.bat
```

✅ **Turėtumėte pamatyti:**
- QR kodą terminale
- URL adresą (pvz: exp://192.168.x.x:8081)

⚠️ **SVARBU:** Palikite ir šį langą atidarytą!

---

## 📱 TELEFONO PRIJUNGIMAS

### **Metodas 1: Tas pats WiFi tinklas** (Greičiausias)

1. Įsitikinkite, kad telefonas ir kompiuteris prijungti prie **to pačio WiFi**
2. Atidarykite **Expo Go** aplikaciją telefone
3. Nuskanuokite **QR kodą** iš terminalo
4. Aplikacija pradės krautis

### **Metodas 2: Skirtingi tinklai** (Su Tunnel)

Jei telefonas ir kompiuteris skirtinguose tinkluose:

1. Frontend jau paleidžiamas su `--tunnel` flag
2. Pirmą kartą tunnel užkrauna ilgiau (~1-2 min)
3. Nuskanuokite QR kodą
4. Veiks per bet kokį internetą

⚠️ **Pastaba:** Tunnel gali būti lėtesnis, bet veikia visur.

---

## 🔍 PROBLEMŲ SPRENDIMAS

### **Backend nepasileidžia:**

**Klaida: "Python not found"**
```batch
# Patikrinkite Python instaliaciją:
python --version

# Jei neranda - įdiekite Python ir pažymėkite "Add to PATH"
```

**Klaida: MongoDB connection**
```batch
# Patikrinkite backend\.env failą
# Įsitikinkite kad MONGO_URL teisingas
```

**Klaida: Port 8001 užimtas**
```batch
# Pakeiskite portą backend\.env:
PORT=8002

# IR frontend\.env:
EXPO_PUBLIC_BACKEND_URL=http://localhost:8002
```

---

### **Frontend nepasileidžia:**

**Klaida: "Node not found"**
```batch
# Patikrinkite Node.js instaliaciją:
node --version
npm --version
```

**Klaida: "fetch failed"**
```
Jau išspręsta su EXPO_OFFLINE=1 .env faile
```

**Klaida: "Cannot find module"**
```batch
# Ištrinkite node_modules ir bandykite iš naujo:
rmdir /s /q node_modules
npm install
```

**Tunnel neveikia:**
```batch
# Pabandykite be tunnel (tik jei tame pačiame WiFi):
npx expo start
```

---

### **Telefone neatsidaro aplikacija:**

**QR kodas nuskanuotas, bet nieko nevyksta:**
- Patikrinkite ar telefonui yra interneto ryšys
- Pabandykite perkrauti Expo Go aplikaciją
- Patikrinkite ar backend serveris veikia

**Aplikacija įsikrovė, bet API errors:**
- Patikrinkite `frontend\.env` - ar `EXPO_PUBLIC_BACKEND_URL` teisingas
- Jei naudojate tą patį WiFi - turi būti kompiuterio IP (192.168.x.x:8001)
- Jei skirtingi tinklai - reikės ngrok setup (žr. toliau)

---

## 🌐 SKIRTINGŲ TINKLŲ SETUP (ngrok)

Jei telefonas ir kompiuteris **skirtinguose tinkluose** ir tunnel neveikia:

### 1. **Įdiekite ngrok:**
- Parsisiųskite: https://ngrok.com/download
- Registruokitės ir gaukite auth token

### 2. **Setup ngrok backend:**
```batch
ngrok http 8001
```

Gausite URL tipo: `https://abc123.ngrok.io`

### 3. **Atnaujinkite frontend .env:**
```env
EXPO_PUBLIC_BACKEND_URL=https://abc123.ngrok.io
```

### 4. **Perkraukite frontend:**
```batch
# Sustabdykite frontend (Ctrl+C)
npx expo start --tunnel
```

---

## ✅ TESTAVIMAS

### 1. **Patikrinkite backend:**
Atidarykite naršyklėje:
```
http://localhost:8001/docs
```

Turėtumėte pamatyti FastAPI dokumentaciją.

### 2. **Patikrinkite frontend telefone:**
- Nuskanuokite QR kodą Expo Go
- Aplikacija turėtų įsikrauti
- Pabandykite "Pradėti darbą" mygtuką
- Patikrinkite ar GPS veikia

### 3. **Patikrinkite email siuntimą:**
- Pradėkite darbo sesiją
- Užbaikite darbo sesiją
- Patikrinkite ar atėjo email į pauliusbosas.nvc@gmail.com

---

## 📂 PROJEKTO STRUKTŪRA

```
C:\VirsvalandziaiWindows\
├── backend/
│   ├── .env                        # MongoDB + Gmail nustatymai
│   ├── server.py                   # FastAPI serveris
│   ├── requirements.txt            # Python bibliotekos
│   ├── install_dependencies.bat    # Python setup
│   └── start_backend.bat          # Backend paleidimas
│
├── frontend/
│   ├── .env                        # Backend URL nustatymai
│   ├── app/                        # Expo screens
│   ├── package.json                # npm paketai
│   ├── install_dependencies.bat    # npm setup
│   └── start_frontend.bat         # Frontend paleidimas
│
└── WINDOWS_SETUP_LT.md            # Ši instrukcija
```

---

## 🎯 KASDIENIO NAUDOJIMO WORKFLOW

### **Kas rytą paleisti:**

1. **Backend (1 Command Prompt langas):**
```batch
cd C:\VirsvalandziaiWindows\backend
start_backend.bat
```

2. **Frontend (2 Command Prompt langas):**
```batch
cd C:\VirsvalandziaiWindows\frontend
start_frontend.bat
```

3. **Telefone:**
- Atidarykite Expo Go
- Nuskanuokite QR kodą
- Naudokite aplikaciją

### **Sustabdyti:**
- Abiejuose languose paspauskite `Ctrl+C`
- Uždaryti langus

---

## 📞 PAGALBA

### **Dažnos klaidos:**
- ❌ Backend neveikia → Patikrinkite MongoDB URL
- ❌ Frontend neranda backend → Patikrinkite IP adresą .env
- ❌ Telefonas nerodo aplikacijos → Patikrinkite WiFi / tunnel
- ❌ Email nesiunčia → Patikrinkite Gmail credentials

### **Naudingi komandos:**
```batch
# Backend testas:
curl http://localhost:8001/api/health

# Išvalyti cache:
npx expo start -c

# Perkrauti su debug:
npx expo start --tunnel --dev-client
```

---

## 🎉 SĖKMĖS!

Jei kilo klausimų - rašykite!