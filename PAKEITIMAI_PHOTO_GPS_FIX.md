# 🔧 PAKEITIMAI - Nuotraukų ir GPS Taisymai

## ✅ KAS BUVO PATAISYTA (2025-11-03)

### **1. 📷 Nuotraukų Saugojimas**

**Problema:** Nuotraukos nebuvo saugojamos į MongoDB, nors mygtukas "Išsaugoti" veikė.

**Sprendimas:**
- ✅ `camera.tsx` dabar siunčia **base64** nuotrauką (ne URI)
- ✅ Pridėtas `photoBase64` state atskirai nuo `photoUri`
- ✅ Pridėtas logging (`console.log`) kad matytumėte kas vyksta
- ✅ Pataisytas error handling su detalesniais pranešimais

**Kaip veikia dabar:**
1. Padarote nuotrauką → kamera įrašo base64
2. Spaudžiate "Išsaugoti" → siunčia base64 į backend
3. Backend išsaugo į MongoDB `sessions` collection

---

### **2. 🎨 UI Patobulinimai**

**Pakeitimai:**
- ✅ Mygtukai **ovalo formos** (borderRadius: 50)
- ✅ Mygtukas "Iš naujo" ir "Išsaugoti" **telpa ekrane**
- ✅ Didesni icon'ai (28px vietoj 24px)
- ✅ Geresnis spacing tarp mygtukų

---

### **3. 📍 Background Location Permission**

**Problema:** Background location tracking nebuvo prašomas.

**Sprendimas:**
- ✅ Pridėtas `Location.requestBackgroundPermissionsAsync()` 
- ✅ Pirma prašo foreground permission, tada background
- ✅ Background permission **rekomenduojamas** bet ne būtinas

**Kaip įjungti:**
1. Pradėkite darbo sesiją
2. Kai prašo permissions - leiskite "Always" arba "Allow While Using App"
3. Jei neveikia - eikite į iPhone Settings → Viršvalandžiai App → Location → "Always"

---

### **4. 📍 Geofencing / Automatinis Email**

**Pakeitimai:**
- ✅ Pataisytas `locationCheckRef` - dabar interval'as teisingai išvalomas
- ✅ Pridėtas detalus logging konsolėje (emoji su logging)
- ✅ Geofencing check'as kas 5 minutes
- ✅ Automatinis email kai:
  - Už geofence ribos (pvz: >100m nuo darbo vietos)
  - IR viršvalandžiai viršyti (pvz: >5 min po darbo pabaigos laiko)

**Console logging pavyzdys:**
```
📍 Starting location check (every 5 minutes)...
📍 Checking location...
Current location: 54.7746, 25.3021
Work location: 54.7745, 25.3020
Geofence radius: 100m
Distance from work: 45.23m
✅ Inside work zone (45.23m <= 100m)
```

**Jei už ribos:**
```
🚨 Outside work zone! Distance: 125.50m > Radius: 100m
Overtime check: 8 minutes vs threshold 5 minutes
✅ Overtime threshold met: 8 >= 5 minutes
📧 Triggering auto-email...
```

---

## ⚠️ SVARBIOS PASTABOS

### **Expo Go Ribojimai:**

**Background Location Tracking** Expo Go aplikacijoje turi ribojimų:
- ✅ Veikia kai app **aktyvus** (foreground)
- ⚠️ Gali neveikti kai app **fone** (background)
- ⚠️ iOS gali nutraukti background process po kelių minučių

**Sprendimai:**
1. **Laikykite app aktyvų** kol dirbate (ekranas įjungtas)
2. **Arba sukurkite Standalone Build** (ne Expo Go):
   - Standalone build turi visas background funkcijas
   - Instrukcijos: `STANDALONE_BUILD_INSTRUKCIJOS.md`

### **Kaip Testuoti:**

**Nuotraukos:**
1. Pradėti darbo sesiją
2. Fotografuoti
3. Išsaugoti
4. Baigti darbo sesiją
5. Patikrinti MongoDB ar nuotraukos išsaugotos
6. Email'e turėtų būti nuotraukos

**Geofencing:**
1. Settings → Nustatyti darbo vietos koordinates
2. Nustatyti geofence radius (pvz: 100m)
3. Nustatyti overtime threshold (pvz: 5 min)
4. Pradėti darbo sesiją
5. Laukti iki darbo pabaigos laiko + 5 min
6. Išeiti iš 100m zonos
7. Laukti 5 minutes → turėtų automatiškai išsiųsti email

---

## 🔍 DEBUGGING

### **Kaip matyti console logs:**

**Expo Go app (iPhone):**
1. Papurtyti telefoną (shake gesture)
2. Pasirinkti "Show Performance Monitor"
3. ARBA žiūrėti logs kompiuteryje kur veikia `npx expo start`

**Console logging simboliai:**
- 📍 = Location check
- ✅ = Success
- ⚠️ = Warning
- ❌ = Error
- 🚨 = Outside geofence
- 📧 = Email being sent
- 📷 = Photo operation

---

## 📝 WINDOWS DEPLOYMENT

Visi šie pakeitimai **automatiškai veiks** Windows deployment:
- ✅ Backend `.env` jau turi `SENDER_EMAIL` ir `SENDER_PASSWORD`
- ✅ Frontend teisingai jungiasi prie backend
- ✅ MongoDB nuotraukų saugojimas veiks
- ✅ Email siuntimas veiks

**Nieko nereikia keisti Windows setup!**

---

## 🧪 TESTAVIMAS

### **Testuokite šiuos dalykus:**

#### **1. Nuotraukų saugojimas:**
- [ ] Fotografuoti darbo metu
- [ ] Išsaugoti nuotrauką
- [ ] Baigti darbo sesiją
- [ ] Patikrinti MongoDB: `db.sessions.find().pretty()`
- [ ] Turi būti `photos` array su base64 string

#### **2. Email su nuotraukomis:**
- [ ] Pradėti sesiją
- [ ] Padaryt 1-2 nuotraukas
- [ ] Baigti sesiją
- [ ] Gauti email
- [ ] Email turi turėti prisegtas nuotraukas (`.jpg` failai)

#### **3. Geofencing (jei galima testuoti):**
- [ ] Nustatyti work location Settings'uose
- [ ] Pradėti sesiją darbo vietoje
- [ ] Išeiti iš darbo vietos (>100m)
- [ ] Laukti 5 min po scheduled end time
- [ ] Patikrinti ar automatiškai išsiuntė email

#### **4. Background permissions:**
- [ ] Pradėti sesiją
- [ ] Leisti location permissions
- [ ] Patikrinti iPhone Settings → App → Location = "Always"

---

## ❓ TROUBLESHOOTING

### **"Nuotrauka neišsisaugo":**
- Patikrinkite console logs
- Turi matyti: `Photo taken, base64 length: XXXX`
- Turi matyti: `Saving photo, session_id: XXX`
- Jei klaida - žiūrėkite error message

### **"Email be nuotraukų":**
- Patikrinkite MongoDB ar nuotraukos išsaugotos
- `db.sessions.find({photos: {$exists: true}}).count()`
- Jei 0 - nuotraukos nesaugojamos į DB

### **"Geofencing neveikia":**
- Laikykite app aktyvų (ne background)
- Patikrinkite console logs - turi būti "📍 Checking location..."
- Patikrinkite Settings ar work_location nustatyta
- Expo Go background ribojimai - reikia standalone build

### **"Background permission neprašo":**
- Pirma turi leisti foreground permission
- iPhone Settings → App → Location → "Always"
- Arba pabandykite iš naujo instaliuoti app

---

## ✨ KAS VEIKIA DABAR

- ✅ Nuotraukų fotografavimas
- ✅ Nuotraukų saugojimas į MongoDB
- ✅ Email siuntimas su nuotraukomis
- ✅ GPS tracking darbo sesijos metu
- ✅ Geofencing detection (foreground)
- ✅ Automatinis email kai už ribos + viršvalandžiai
- ✅ Background location permission request
- ⚠️ Background geofencing (ribojimas Expo Go)

---

**Sukurta: 2025-11-03**
**Versija: Windows Deployment v1.1**
