# 📦 FAILŲ SĄRAŠAS - KĄ KOPIJUOTI Į WINDOWS

## ✅ SUKURTI NAUJI FAILAI (BŪTINA!)

Šie failai buvo sukurti specialiai Windows deployment ir **BŪTINA** juos turėti:

### **Root Directory** (`C:\VirsvalandziaiWindows\`)
```
✅ start_all.bat                       - Viskas viename paleidimas
✅ WINDOWS_SETUP_LT.md                - Pilna instrukcija
✅ GREITAS_STARTAS_WINDOWS.md         - Greitas startas
✅ WINDOWS_DEPLOYMENT_SUMMARY.md      - Sukurtų failų aprašymas
✅ KAIP_PARSISIUSTI_WINDOWS.md        - Parsisiuntimo instrukcija
✅ FAILŲ_SARASAS_WINDOWS.md           - Šis failas
```

### **Backend Directory** (`C:\VirsvalandziaiWindows\backend\`)
```
✅ .env                               - MongoDB + Gmail credentials
✅ install_dependencies.bat          - Python setup
✅ start_backend.bat                 - Backend paleidimas
📄 server.py                         - FastAPI aplikacija
📄 requirements.txt                  - Python dependencies
```

### **Frontend Directory** (`C:\VirsvalandziaiWindows\frontend\`)
```
✅ .env                               - Expo konfigūracija
✅ install_dependencies.bat          - npm setup
✅ start_frontend.bat                - Frontend paleidimas
📁 app/                              - Visi screen'ai
   ├── _layout.tsx
   ├── index.tsx
   ├── camera.tsx
   ├── settings.tsx
   ├── schedule.tsx
   └── history.tsx
📄 api.ts                            - API client
📄 package.json                      - npm dependencies
📄 app.json                          - Expo config
📄 tsconfig.json                     - TypeScript config
📄 metro.config.js                   - Metro bundler config
📄 babel.config.js                   - Babel config
```

---

## 📋 VISI REIKALINGI FAILAI (PILNAS SĄRAŠAS)

### **Backend** (`C:\VirsvalandziaiWindows\backend\`)

| Failas | Aprašymas | Sukurta? |
|--------|-----------|----------|
| `.env` | MongoDB + Gmail credentials | ✅ NAUJAS |
| `server.py` | FastAPI backend aplikacija | 📄 Egzistuoja |
| `requirements.txt` | Python bibliotekos | 📄 Egzistuoja |
| `install_dependencies.bat` | Python setup skriptas | ✅ NAUJAS |
| `start_backend.bat` | Backend paleidimo skriptas | ✅ NAUJAS |

### **Frontend** (`C:\VirsvalandziaiWindows\frontend\`)

| Failas/Aplankas | Aprašymas | Sukurta? |
|----------------|-----------|----------|
| `.env` | Expo konfigūracija | ✅ NAUJAS |
| `install_dependencies.bat` | npm setup skriptas | ✅ NAUJAS |
| `start_frontend.bat` | Frontend paleidimo skriptas | ✅ NAUJAS |
| `app/` | Visi screen'ai | 📁 Aplankas |
| `app/_layout.tsx` | Layout komponentas | 📄 Egzistuoja |
| `app/index.tsx` | Pagrindinis ekranas | 📄 Egzistuoja |
| `app/camera.tsx` | Kameros ekranas | 📄 Egzistuoja |
| `app/settings.tsx` | Nustatymai | 📄 Egzistuoja |
| `app/schedule.tsx` | Grafikas | 📄 Egzistuoja |
| `app/history.tsx` | Istorija | 📄 Egzistuoja |
| `api.ts` | Centralizuotas API client | 📄 Egzistuoja |
| `package.json` | npm dependencies | 📄 Egzistuoja |
| `app.json` | Expo konfigūracija | 📄 Egzistuoja |
| `tsconfig.json` | TypeScript config | 📄 Egzistuoja |
| `metro.config.js` | Metro bundler | 📄 Egzistuoja |
| `babel.config.js` | Babel config | 📄 Egzistuoja |

### **Root** (`C:\VirsvalandziaiWindows\`)

| Failas | Aprašymas | Sukurta? |
|--------|-----------|----------|
| `start_all.bat` | Backend + Frontend paleidimas | ✅ NAUJAS |
| `WINDOWS_SETUP_LT.md` | Pilna setup instrukcija | ✅ NAUJAS |
| `GREITAS_STARTAS_WINDOWS.md` | Greitas startas (5 min) | ✅ NAUJAS |
| `WINDOWS_DEPLOYMENT_SUMMARY.md` | Setup aprašymas | ✅ NAUJAS |
| `KAIP_PARSISIUSTI_WINDOWS.md` | Parsisiuntimo gidas | ✅ NAUJAS |
| `FAILŲ_SARASAS_WINDOWS.md` | Šis failas | ✅ NAUJAS |

---

## 🚫 KO NEREIKIA KOPIJUOTI

Šie failai/aplankai **NEREIKALINGI** Windows setup'ui:

```
❌ backend/Dockerfile                 - Tik Docker deployment
❌ backend/.dockerignore              - Tik Docker
❌ backend/railway.json               - Tik Railway
❌ backend/Procfile                   - Tik Railway
❌ backend/start.sh                   - Tik Linux
❌ backend/start_server.py            - Tik Railway
❌ backend/.railwayignore             - Tik Railway
❌ backend/requirements_simple.txt    - Backup failas
❌ backend/requirements_fixed.txt     - Backup failas

❌ frontend/node_modules/             - Bus generuota su npm install
❌ frontend/.expo/                    - Cache aplankas
❌ frontend/.metro-cache/             - Cache aplankas
❌ frontend/README_WINDOWS.md         - Senas failas (naudok naujus)
❌ frontend/README_WINDOWS_LT.md      - Senas failas
❌ frontend/QUICK_START_LT.md         - Senas failas
❌ frontend/create_env.bat            - Senas failas (.env jau sukurtas)
❌ frontend/start_server.bat          - Senas failas (naudok start_frontend.bat)
❌ frontend/start_server_debug.bat    - Senas failas
❌ frontend/test_npm.bat              - Test failas

❌ .nixpacks.json                     - Cloud deployment
❌ Dockerfile (root)                  - Cloud deployment
❌ railway.json (root)                - Cloud deployment
❌ backend_test.py                    - Test failas
❌ model.patch                        - Patch failas
❌ test_result.md                     - Test rezultatai
❌ README_LT.md                       - Senas README
❌ EXPO_GO_LIMITATIONS_LT.md          - Sena dokumentacija
❌ RAILWAY_*.md                       - Railway deployment docs
❌ DEPLOYMENT_READY.md                - Sena deployment doc
```

---

## 📊 STATISTIKA

### **Viso failų reikia:**
- ✅ **11 naujų failų** (batch scripts ir dokumentacija)
- 📄 **~20 egzistuojančių failų** (kodas)
- 📁 **3 pagrindiniai aplankai** (backend, frontend, root)

### **Bendra struktūra:**
```
C:\VirsvalandziaiWindows\        (~30 failų + dokumentacija)
├── backend/                     (5 failai)
├── frontend/                    (15+ failų + app aplankas)
└── *.bat + *.md                 (11 failų)
```

---

## 🎯 KAIP NAUDOTI ŠĮ SĄRAŠĄ

### **Metodas 1: Rankinis kopijavimas**
1. Eikite per šį sąrašą
2. Kopijuokite kiekvieną failą/aplanką į Windows
3. Patikrinkite ✅ pažymėtas pozicijas

### **Metodas 2: Git**
```bash
git clone <REPO> C:\VirsvalandziaiWindows
```

### **Metodas 3: ZIP archyvas**
1. Sukurkite ZIP su visais failais iš sąrašo
2. Išarchyvuokite į `C:\VirsvalandziaiWindows\`

---

## ✅ TIKRINIMO CHECKLIST

Po kopijavimo, patikrinkite:

- [ ] Egzistuoja `C:\VirsvalandziaiWindows\backend\` aplankas
- [ ] Egzistuoja `C:\VirsvalandziaiWindows\frontend\` aplankas
- [ ] `backend\.env` failas su MongoDB URL
- [ ] `backend\install_dependencies.bat` egzistuoja
- [ ] `backend\start_backend.bat` egzistuoja
- [ ] `frontend\.env` failas su EXPO_OFFLINE=1
- [ ] `frontend\install_dependencies.bat` egzistuoja
- [ ] `frontend\start_frontend.bat` egzistuoja
- [ ] `frontend\app\` aplankas su visais .tsx failais
- [ ] `start_all.bat` root direktorijoje
- [ ] Visi 6 dokumentacijos .md failai

---

## 📞 KITAS ŽINGSNIS

Po kopijavimo → skaitykite **GREITAS_STARTAS_WINDOWS.md** 🚀

---

**Sukurta: 2025-11-03**
