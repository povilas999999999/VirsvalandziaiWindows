# ⚡ WINDOWS SETUP ATNAUJINIMAS - JSON Storage

## 🎯 SVARBŪS PAKEITIMAI

**MongoDB pašalinta!** Dabar viskas JSON failuose Windows kompiuteryje.

---

## 📦 NAUJA STRUKTŪRA

```
C:\VirsvalandziaiWindows\
├── backend/
│   ├── data/                    ← NAUJAS! Visi duomenys čia
│   │   ├── sessions.json
│   │   ├── schedules.json
│   │   ├── settings.json
│   │   └── photos/             ← Nuotraukos čia
│   ├── .env
│   ├── server.py
│   ├── requirements.txt         ← ATNAUJINTA (be MongoDB)
│   ├── install_dependencies.bat
│   └── start_backend.bat
│
├── frontend/
│   ├── .env                     ← ATNAUJINTA
│   ├── app/
│   ├── package.json
│   ├── install_dependencies.bat
│   └── start_frontend.bat
│
└── start_all.bat
```

---

## ✅ KAS PASIKEITĖ

### **1. Backend .env**

**BUVO:**
```env
MONGO_URL=mongodb+srv://...
DB_NAME=overtime_tracker
SENDER_EMAIL=...
SENDER_PASSWORD=...
PORT=8001
```

**DABAR:**
```env
# Email Configuration
SENDER_EMAIL=pauliusbosas.nvc@gmail.com
SENDER_PASSWORD=afsgfbwuirqgyafg

# Server Configuration
PORT=8001
HOST=0.0.0.0

# Data Storage
# Visi duomenys backend/data/ direktorijoje
```

### **2. Requirements.txt**

**Pašalinta:**
- ❌ `motor` (MongoDB driver)
- ❌ `pymongo` (MongoDB client)

**Palikta:**
- ✅ `fastapi`
- ✅ `uvicorn`
- ✅ `pandas` (CSV parsing)
- ✅ Visi kiti

### **3. Data Saugojimas**

**BUVO:** MongoDB Atlas (cloud)
**DABAR:** JSON failai + .jpg nuotraukos (`backend/data/`)

---

## 🚀 WINDOWS SETUP (ATNAUJINTA)

### **ŽINGSNIS 1: Reikalavimai**

Tas pats kaip anksčiau:
- ✅ Python 3.9+
- ✅ Node.js 18+
- ❌ **MongoDB NEBEREIKIA!**

### **ŽINGSNIS 2: Backend Setup**

```batch
cd C:\VirsvalandziaiWindows\backend
install_dependencies.bat
```

**Pirmas paleidimas sukurs:**
- `data/sessions.json`
- `data/schedules.json`
- `data/settings.json`
- `data/photos/` (aplankas)

### **ŽINGSNIS 3: Frontend Setup**

```batch
cd C:\VirsvalandziaiWindows\frontend
install_dependencies.bat
```

**Frontend .env turi būti:**
```env
EXPO_OFFLINE=1
EXPO_USE_FAST_RESOLVER=1
EXPO_PUBLIC_BACKEND_URL=http://localhost:8001
```

### **ŽINGSNIS 4: Paleisti**

```batch
cd C:\VirsvalandziaiWindows
start_all.bat
```

ARBA atskirai:
```batch
# Backend langas:
cd backend
start_backend.bat

# Frontend langas:
cd frontend
start_frontend.bat
```

---

## 📂 DATA DIREKTORIJA

### **Kas yra `backend/data/`?**

Čia saugomi **visi** programėlės duomenys:

1. **sessions.json** - Visos darbo sesijos
   - Kada pradėta/baigta
   - GPS koordinatės
   - Viršvalandžiai
   - Nuotraukų failų vardai

2. **schedules.json** - Darbo grafikai
   - Mėnesio darbo dienos
   - Pradžios/pabaigos laikai

3. **settings.json** - Programos nustatymai
   - Email recipient
   - Geofence radius
   - Overtime threshold
   - Work location

4. **photos/** - Visos darbo nuotraukos
   - `.jpg` failai
   - Galima atidaryti Windows Photo Viewer
   - Filename: `sessionid_index_uuid.jpg`

---

## 💾 BACKUP

**Dabar labai paprastas backup:**

```batch
# Backup
xcopy /E /I C:\VirsvalandziaiWindows\backend\data C:\Backup\data_2025-11-04

# Restore
xcopy /E /I C:\Backup\data_2025-11-04 C:\VirsvalandziaiWindows\backend\data
```

ARBA tiesiog **copy/paste `data/` folderį** Windows Explorer!

---

## 🧪 TESTAVIMAS

### **1. Patikrinti data struktūrą:**

```batch
cd C:\VirsvalandziaiWindows\backend\data
dir
```

Turėtumėte matyti:
```
sessions.json
schedules.json
settings.json
photos\
```

### **2. Pradėti darbo sesiją:**

1. Paleisti backend ir frontend
2. Atidaryti app telefone (Expo Go)
3. Pradėti darbo sesiją
4. Patikrinti `data/sessions.json` - turi būti nauja sesija

### **3. Padaryt nuotrauką:**

1. Padaryt nuotrauką app
2. Išsaugoti
3. Patikrinti `data/photos/` - turi būti `.jpg` failas
4. Atidaryti nuotrauką Windows Photo Viewer ✅

### **4. Baigti sesiją ir siųsti email:**

1. Baigti darbo sesiją
2. Siųsti email
3. Patikrinti email - turi būti nuotraukos

---

## 🔧 TROUBLESHOOTING

### **"Backend nepasileidžia"**

**Tikrinti:**
1. Python įdiegtas: `python --version`
2. Dependencies įdiegti: `pip list | findstr fastapi`
3. Port 8001 ne užimtas: `netstat -ano | findstr :8001`

**Sprendimas:**
```batch
cd backend
pip install -r requirements.txt
python server.py
```

### **"Data direktorija neegzistuoja"**

Backend automatiškai sukurs pirmo paleidimo metu. Jei ne:

```batch
cd C:\VirsvalandziaiWindows\backend
mkdir data
mkdir data\photos
echo [] > data\sessions.json
echo [] > data\schedules.json
echo {} > data\settings.json
```

### **"Nuotraukos nesisaugo"**

**Tikrinti:**
1. `data/photos/` direktorija egzistuoja
2. Backend logs (`backend\` lange)
3. Permission problema (Windows)

**Sprendimas:**
```batch
cd C:\VirsvalandziaiWindows\backend
icacls data /grant Everyone:(OI)(CI)F /T
```

### **"Email be nuotraukų"**

**Tikrinti:**
1. Ar nuotraukos saugomos `data/photos/`
2. Ar `sessions.json` turi `photo_ids` array
3. Backend logs dėl email attachment errors

---

## ✨ PRIVALUMAI (JSON Storage)

### **1. Paprastumas:**
- ✅ Viskas vietiniame PC
- ✅ Nereikia MongoDB cloud
- ✅ Nereikia internet duomenims

### **2. Backup:**
- ✅ Tiesiog copy `data/` folder
- ✅ Human-readable JSON
- ✅ Nuotraukos kaip .jpg failai

### **3. Windows Integration:**
- ✅ Atidaryti nuotraukas Windows Explorer
- ✅ Edit JSON Notepad++
- ✅ Export data lengvai

### **4. Greitis:**
- ✅ Greitesnis backend startup
- ✅ Local disk I/O (greičiau nei cloud)

### **5. Kaina:**
- ✅ Nėra MongoDB subscription
- ✅ Viskas veltui

---

## 📋 ATNAUJINTOS INSTRUKCIJOS

Visi šie dokumentai atnaujinti:

1. **WINDOWS_SETUP_LT.md** - Pilna setup instrukcija
2. **GREITAS_STARTAS_WINDOWS.md** - 5 min startas  
3. **JSON_STORAGE_MIGRATION.md** - Detali migracija
4. **WINDOWS_DEPLOYMENT_SUMMARY.md** - Visų failų aprašymas

---

## 🎯 KAS VEIKIA

- ✅ Darbo sesijų pradžia/pabaiga
- ✅ GPS tracking
- ✅ Nuotraukų fotografavimas ir saugojimas
- ✅ Email siuntimas su nuotraukomis
- ✅ Grafik ų įkėlimas (CSV/TXT)
- ✅ Viršvalandžių skaičiavimas
- ✅ Visi settings
- ✅ Background location permission
- ✅ Geofencing (foreground)

---

**Windows deployment READY su JSON storage! 🎉**

**Data location:** `C:\VirsvalandziaiWindows\backend\data\`

**Backup:** Tiesiog copy/paste `data/` folder ✅
