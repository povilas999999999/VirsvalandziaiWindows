# 🔄 MongoDB → JSON Storage - Migracija

## ✅ KAS PASIKEITĖ

**Didelis architektūrinis pokytis:** Visiškai pašalintas MongoDB, visi duomenys dabar JSON failuose + lokalūs photo failai.

---

## 📂 NAUJA DATA STRUKTŪRA

```
C:\VirsvalandziaiWindows\backend\data\
├── sessions.json       - Visos darbo sesijos
├── schedules.json      - Darbo grafikai
├── settings.json       - App nustatymai
└── photos/            - Nuotraukų aplankas
    ├── session1_0_abc123.jpg
    ├── session1_1_def456.jpg
    └── ...
```

---

## 🎯 KO NEBEREIKIA

### **MongoDB Atlas:**
- ❌ Nebereikia MongoDB cloud account
- ❌ Nebereikia MONGO_URL .env
- ❌ Nebereikia internet connection duomenims

### **Dependencies:**
- ❌ Pašalinta `motor`
- ❌ Pašalinta `pymongo`

---

## ✅ NAUJA KONFIGŪRACIJA

### **Backend .env:**

**BUVO:**
```env
MONGO_URL=mongodb+srv://...
DB_NAME=overtime_tracker
SENDER_EMAIL=...
SENDER_PASSWORD=...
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

---

## 📝 SESSIONS.JSON Struktūra

```json
[
  {
    "id": "abc123-def456",
    "date": "2025-11-04",
    "start_time": "2025-11-04T08:00:00+02:00",
    "end_time": "2025-11-04T18:30:00+02:00",
    "latitude": 54.7745,
    "longitude": 25.3020,
    "scheduled_start": "08:00",
    "scheduled_end": "17:00",
    "overtime_minutes": 90,
    "photo_ids": [
      "abc123_0_xyz789.jpg",
      "abc123_1_qwe456.jpg"
    ],
    "email_sent": true
  }
]
```

---

## 📝 SETTINGS.JSON Struktūra

```json
{
  "recipient_email": "povilas999999999@yahoo.com",
  "email_subject": "Prašau apmokėti už viršvalandžius",
  "email_body_template": "...",
  "geofence_radius": 100,
  "overtime_threshold_minutes": 5,
  "end_of_day_reminder_minutes": 15,
  "auto_send_email_on_geofence": false,
  "work_location": {
    "latitude": 54.7745,
    "longitude": 25.3020
  },
  "updated_at": "2025-11-04T10:30:00+02:00"
}
```

---

## 📝 SCHEDULES.JSON Struktūra

```json
[
  {
    "id": "schedule-xyz",
    "month": "2025-11",
    "work_days": [
      {
        "date": "2025-11-01",
        "start": "08:00",
        "end": "17:00"
      },
      {
        "date": "2025-11-02",
        "start": "08:00",
        "end": "17:00"
      }
    ],
    "uploaded_at": "2025-11-01T10:00:00+02:00"
  }
]
```

---

## 🖼️ NUOTRAUKŲ SAUGOJIMAS

### **BUVO (MongoDB):**
- Nuotraukos saugotos kaip base64 string JSON viduje
- Didelis JSON failas
- Sunku atidaryti nuotraukas

### **DABAR (Local files):**
- Nuotraukos saugomos kaip `.jpg` failai
- `backend/data/photos/` direktorijoje
- Filename format: `{session_id}_{index}_{uuid}.jpg`
- Galima atidaryti bet kuria photo viewer programa

**Pavyzdys:**
```
data/photos/
├── abc123_0_xyz789.jpg  (sesijos abc123 pirma nuotrauka)
├── abc123_1_qwe456.jpg  (sesijos abc123 antra nuotrauka)
└── def456_0_asd123.jpg  (sesijos def456 pirma nuotrauka)
```

---

## 🔄 MIGRACIJA NUO MONGODB

### **Seni duomenys:**
- MongoDB duomenys **nebus automatiškai migr uoti**
- Jūsų seni duomenys lieka MongoDB Atlas (jei reikia)
- Galite rankiniu būdu exportuoti iš MongoDB jei reikia

### **Naujas startas:**
- Sistema pradės nuo tuščio `sessions.json`, `schedules.json`, `settings.json`
- Galite iš naujo įkelti darbo grafikus
- Galite iš naujo nustatyti settings

---

## 💾 BACKUP & RESTORE

### **Backup:**
```batch
# Tiesiog nukopijuokite data aplanką
xcopy /E /I C:\VirsvalandziaiWindows\backend\data C:\Backup\data_2025-11-04
```

### **Restore:**
```batch
# Atstatykite data aplanką
xcopy /E /I C:\Backup\data_2025-11-04 C:\VirsvalandziaiWindows\backend\data
```

**Paprastas backup - tiesiog copy/paste `data/` folder!**

---

## 📊 PRIVALUMAI

### **1. Paprastumas:**
- ✅ Viskas vietiniame kompiuteryje
- ✅ Nereikia cloud services
- ✅ Nereikia internet connection duomenims

### **2. Greitis:**
- ✅ Greitesnis backend startup
- ✅ Greitesni read/write operations (local disk)
- ✅ Nėra network latency

### **3. Backup:**
- ✅ Lengvai backup (copy folder)
- ✅ Human-readable JSON
- ✅ Nuotraukos kaip .jpg failai

### **4. Windows Integration:**
- ✅ Galima atsidaryti nuotraukas Windows Explorer
- ✅ Galima edit JSON bet kuriuo text editor
- ✅ Galima export duomenis

### **5. Kaina:**
- ✅ Nėra MongoDB Atlas subscription
- ✅ Viskas veltui

---

## ⚠️ APRIBOJIMAI

### **Skalabilumas:**
- JSON failai geri iki ~1000-5000 sessions
- Jei daugiau - reikia DB arba archyvavimo

### **Concurrent Access:**
- Vienas backend procesas saugiai rašo
- Nėra race conditions (single process)

### **Backup:**
- Nėra auto-backup (reikia rankiniu būdu)
- Rekomenduojama reguliariai kopijuoti `data/` folder

---

## 🧪 TESTAVIMAS

### **1. Tikrinti data failus:**
```batch
cd C:\VirsvalandziaiWindows\backend\data
dir
```

Turėtumėte matyti:
- `sessions.json`
- `schedules.json`
- `settings.json`
- `photos\` (aplankas)

### **2. Pradėti sesiją:**
1. Pradėti darbo sesiją app
2. Patikrinti `sessions.json` - turi būti nauja sesija

### **3. Padaryt nuotrauką:**
1. Padaryt nuotrauką app
2. Išsaugoti
3. Patikrinti `data/photos/` - turi būti .jpg failas
4. Atidaryti nuotrauką Windows Photo Viewer

### **4. Baigti sesiją:**
1. Baigti darbo sesiją
2. Siųsti email
3. Patikrinti email - turi būti nuotraukos

---

## 🔧 TROUBLESHOOTING

### **"sessions.json not found"**
- Backend automatiškai sukurs jei neegzistuoja
- Patikrinkite ar backend/data/ direktorija egzistuoja

### **"Photo not saved"**
- Patikrinkite ar backend/data/photos/ direktorija egzistuoja
- Patikrinkite backend logs
- Gali būti permission problema (Windows)

### **"Email be nuotraukų"**
- Patikrinkite ar photo_ids masyvas sessions.json
- Patikrinkite ar photo failai egzistuoja photos/ direktorijoje
- Patikrinkite backend logs dėl attachment errors

### **"JSON parse error"**
- Gali būti sugadintas JSON failas
- Restore iš backup
- Arba perkurti tuščią failą:
  ```json
  []  // sessions.json, schedules.json
  {}  // settings.json
  ```

---

## 📋 REQUIREMENTS.TXT PAKEITIMAI

### **BUVO:**
```
fastapi==0.110.1
uvicorn[standard]==0.38.0
motor==3.7.1            ❌ PAŠALINTA
pymongo==4.15.3         ❌ PAŠALINTA
python-dotenv==1.1.1
pydantic==2.12.0
python-multipart==0.0.20
pandas==2.3.3
openpyxl==3.1.2
```

### **DABAR:**
```
fastapi==0.110.1
uvicorn[standard]==0.38.0
python-dotenv==1.1.1
pydantic==2.12.0
python-multipart==0.0.20
pandas==2.3.3
openpyxl==3.1.2
```

---

## ✨ REZULTATAS

- ✅ **Paprastesnis setup** - nereikia MongoDB
- ✅ **Greites nis** - local disk I/O
- ✅ **Pigiau** - nėra cloud costs
- ✅ **Lengviau backup** - copy `data/` folder
- ✅ **Human-readable** - JSON + .jpg failai
- ✅ **Windows friendly** - galima atidaryti/edit

---

**Windows deployment READY su JSON storage! 🎉**

**Data location:** `C:\VirsvalandziaiWindows\backend\data\`
