# 🚀 GREITAS STARTAS - Windows 11

## ✅ **PATAISYTA VERSIJA - 2025-01-28**

Visi `.bat` failai dabar veikia **tiesiai iš `frontend` folderio**!

---

## 📁 **Folder Struktūra Windows:**

```
C:\overtime-tracker\
└── frontend\                      ← VISKAS ČIA!
    ├── app\                       ← React Native screens
    ├── install_dependencies.bat   ← 1. PIRMAS
    ├── create_env.bat            ← 2. ANTRAS  
    ├── start_server.bat          ← 3. TREČIAS (kasdien)
    ├── package.json
    └── ...
```

**SVARBU:** Nukopijuokite **visą `frontend` folderį** į savo Windows!

---

## 🔧 **Setup - 3 Žingsniai:**

### **1️⃣ Instaliuoti Node.js**

**Parsisiųsti:**
- https://nodejs.org/
- Pasirinkti **LTS** versiją
- Instaliuoti
- **RESTARTUOTI WINDOWS!**

**Patikrinti:**
```cmd
node --version
npm --version
```

---

### **2️⃣ Nukopijuoti Frontend į Windows**

Nukopijuokite **`frontend`** folderį į:
```
C:\overtime-tracker\frontend\
```

---

### **3️⃣ Paleisti Setup Scripts**

**Atidarykite CMD (Command Prompt):**
- **Windows + R** → įrašykite `cmd` → Enter

**Eikite į frontend folderį:**
```cmd
cd C:\overtime-tracker\frontend
```

**Paleiskite 3 scripts EILĖS TVARKA:**

#### **A) Instaliuoti Dependencies:**
```cmd
install_dependencies.bat
```
*(Užtruks 2-5 minutes)*

#### **B) Sukurti .env failą:**
```cmd
create_env.bat
```

#### **C) Paleisti Serverį:**
```cmd
start_server.bat
```

**QR kodas pasirodys CMD lange!**

---

## 📱 **iPhone Setup:**

1. **App Store** → Parsisiųsti **"Expo Go"**
2. **Atidaryti Expo Go**
3. **Nuskaityt QR kodą** iš CMD lango (Windows)

**Arba rankinis būdas:**
- Expo Go → "Enter URL manually"
- Įvesti URL iš CMD lango (prasideda `exp://...`)

---

## 🎯 **Kasdieninis Naudojimas:**

**Paleisti aplikaciją:**
```cmd
cd C:\overtime-tracker\frontend
start_server.bat
```

**Sustabdyti:**
- CMD lange: **Ctrl + C**

**SVARBU:**
- ✅ CMD langas turi būti **atidarytas** kol naudojate
- ✅ Jei uždarote CMD → iPhone negalės prisijungti

---

## 🛠️ **Troubleshooting:**

### **1. "Node.js is not installed"**
- Parsisiųskite: https://nodejs.org/
- Instaliuokite LTS
- **Restartuokite Windows**
- Bandykite iš naujo

### **2. "The system cannot find the path specified"**
- Įsitikinkite, kad esate **frontend** folderyje:
  ```cmd
  cd C:\overtime-tracker\frontend
  ```
- Patikrinkite ar failai egzistuoja:
  ```cmd
  dir *.bat
  ```
  Turėtumėte matyti 3 `.bat` failus

### **3. QR kodas neatsiranda**
- Palaukite 30-60 sekundžių (tunnel užima laiko)
- Jei vis dar neveikia:
  ```cmd
  npx expo start --clear
  ```

### **4. iPhone negali prisijungti**
- Patikrinkite Windows Firewall
- Įsitikinkite, kad Expo Go atnaujintas naujausią versiją
- Bandykite: `npx expo start` (be `--tunnel`)

---

## 📝 **Papildoma Info:**

**Backend URL:**
```
https://overtime-tracker-backend-production-3364.up.railway.app
```

**Backend veikia automatiškai Railway** - jums nieko nereikia daryti!

**Funkcionalumas:**
- ✅ Darbo sesijų stebėjimas
- ✅ Viršvalandžių skaičiavimas  
- ✅ Darbo grafikų valdymas (CSV/Excel/TXT)
- ✅ Email siuntimas (Gmail SMTP)
- ✅ Fotografavimas
- ✅ Lokacijos stebėjimas

---

## 📧 **Jei kyla problemų:**

1. Perskaitykite **README_WINDOWS.md** (pilna dokumentacija)
2. Patikrinkite ar Node.js įdiegtas (`node --version`)
3. Patikrinkite ar esate teisingame folderyje (`cd C:\overtime-tracker\frontend`)
4. Bandykite paleisti CMD **kaip Administrator**

---

**Sukurta:** 2025-01-28  
**Versija:** FIXED v2  
**Status:** ✅ READY FOR WINDOWS
