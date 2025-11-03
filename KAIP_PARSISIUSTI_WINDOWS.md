# 📥 KAIP PARSISIŲSTI PROJEKTĄ Į WINDOWS

## 🎯 TIKSLAS

Perkelti visą Viršvalandžių aplikaciją iš šio development environment į jūsų Windows 11 kompiuterį.

---

## 📋 REIKALINGI FAILAI

Jums reikės parsisiųsti **visą projekto struktūrą** į `C:\VirsvalandziaiWindows\`

### **Būtini aplankai:**
```
C:\VirsvalandziaiWindows\
├── backend/
│   ├── .env                        ✅ SUKURTAS
│   ├── server.py
│   ├── requirements.txt
│   ├── install_dependencies.bat    ✅ SUKURTAS
│   └── start_backend.bat          ✅ SUKURTAS
│
├── frontend/
│   ├── .env                        ✅ SUKURTAS
│   ├── app/                        (visi screens)
│   ├── package.json
│   ├── install_dependencies.bat    ✅ SUKURTAS
│   └── start_frontend.bat         ✅ SUKURTAS
│
├── start_all.bat                   ✅ SUKURTAS
├── WINDOWS_SETUP_LT.md            ✅ SUKURTAS
├── GREITAS_STARTAS_WINDOWS.md     ✅ SUKURTAS
└── WINDOWS_DEPLOYMENT_SUMMARY.md  ✅ SUKURTAS
```

---

## 🚀 METODAI PARSISIŲSTI

### **METODAS 1: Git Clone (Rekomenduojama)**

Jei projektas yra GitHub/GitLab:

```bash
cd C:\
git clone <REPOSITORY_URL> VirsvalandziaiWindows
cd VirsvalandziaiWindows
```

### **METODAS 2: ZIP Archyvas**

1. Parsisiųsti visą projekto ZIP failą
2. Išarchyvuoti į `C:\VirsvalandziaiWindows\`
3. Patikrinti kad struktūra atitinka aukščiau pateiktą

### **METODAS 3: Rankinis Kopijavimas**

Jei turite prieigą prie development servery, galite:

1. Sukurti archyvą:
   ```bash
   cd /app
   tar -czf virsvalandziai-windows.tar.gz backend/ frontend/ *.bat *.md
   ```

2. Parsisiųsti archyvą į Windows

3. Išarchyvuoti:
   ```bash
   tar -xzf virsvalandziai-windows.tar.gz -C C:\VirsvalandziaiWindows\
   ```

---

## ✅ TIKRINIMAS PO PARSISIUNTIMO

### **1. Patikrinkite struktūrą:**

```batch
cd C:\VirsvalandziaiWindows
dir
```

Turėtumėte matyti:
- ✅ `backend\` aplanką
- ✅ `frontend\` aplanką
- ✅ `start_all.bat` failą
- ✅ Markdown (.md) dokumentacijos failus

### **2. Patikrinkite backend:**

```batch
cd backend
dir
```

Turėtumėte matyti:
- ✅ `.env` failą (su MongoDB ir Gmail credentials)
- ✅ `server.py`
- ✅ `requirements.txt`
- ✅ `install_dependencies.bat`
- ✅ `start_backend.bat`

### **3. Patikrinkite frontend:**

```batch
cd frontend
dir
```

Turėtumėte matyti:
- ✅ `.env` failą
- ✅ `app\` aplanką su visais screen'ais
- ✅ `package.json`
- ✅ `install_dependencies.bat`
- ✅ `start_frontend.bat`

---

## 🔐 SVARBUS FAILAS: .env

### **Backend .env** turėtų būti:
```env
DB_NAME=overtime_tracker
MONGO_URL=mongodb+srv://overtimeapp:Paulius999999999999@overtime-cluster.ve7v5rn.mongodb.net/overtime_tracker?retryWrites=true&w=majority&appName=overtime-cluster
SENDER_EMAIL=pauliusbosas.nvc@gmail.com
SENDER_PASSWORD=afsgfbwuirqgyafg
PORT=8001
HOST=0.0.0.0
```

### **Frontend .env** turėtų būti:
```env
EXPO_OFFLINE=1
EXPO_USE_FAST_RESOLVER=1
EXPO_PUBLIC_BACKEND_URL=http://localhost:8001
```

**⚠️ SVARBU:** Jei `.env` failai neegzistuoja arba tušti - **sukurkite juos rankiniu būdu** su aukščiau pateiktu turiniu!

---

## 🎬 KAS TOLIAU?

Po parsisiuntimo:

1. **Įdiekite Python ir Node.js** (jei neturite)
   - Python 3.9+: https://www.python.org/downloads/
   - Node.js 18+: https://nodejs.org/

2. **Sekite instrukciją:**
   - Pilna: `WINDOWS_SETUP_LT.md`
   - Greita: `GREITAS_STARTAS_WINDOWS.md`

3. **Backend setup:**
   ```batch
   cd C:\VirsvalandziaiWindows\backend
   install_dependencies.bat
   ```

4. **Frontend setup:**
   ```batch
   cd C:\VirsvalandziaiWindows\frontend
   install_dependencies.bat
   ```

5. **Paleiskite:**
   ```batch
   cd C:\VirsvalandziaiWindows
   start_all.bat
   ```

---

## ❓ PROBLEMOS?

### **".env failas nerastas"**
- Sukurkite rankiniu būdu su aukščiau pateiktu turiniu
- Įsitikinkite kad failas prasideda tašku: `.env` (ne `env.txt`)

### **"Python/Node not found"**
- Įdiekite Python 3.9+ ir Node.js 18+
- Patikrinkite ar pridėti į PATH (instaliacijos metu)

### **"Backend neveikia"**
- Patikrinkite ar MongoDB URL teisingas `.env` faile
- Pabandykite paleisti rankiniu būdu: `python server.py`

### **"Frontend neveikia"**
- Patikrinkite ar Node.js įdiegtas: `node --version`
- Ištrinkite `node_modules` ir bandykite iš naujo

---

## 📞 PAGALBA

Jei kilo problemų su parsisiuntimu ar setup - susisiekite!

**Visa dokumentacija:**
- `WINDOWS_SETUP_LT.md` - Pilna setup instrukcija
- `GREITAS_STARTAS_WINDOWS.md` - 5 min startas
- `WINDOWS_DEPLOYMENT_SUMMARY.md` - Kas buvo sukurta

---

**Sukurta: 2025-11-03**
