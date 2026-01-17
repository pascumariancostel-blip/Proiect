# JOC SIMPLU GHICIT NUMAR

## Autor
- **Nume:** Pascu Marian
- **Grupă:** 3.1
- **Email:** marian-costel.pascu@student.upt.ro
- **An academic:** 2025-2026
## Descriere
Un joc interactiv unde utilizatorul ghicește un număr generat aleatoriu, cu
diferite niveluri de dificultate și sistem de scoruri. Este ideal pentru a învăța logica
interactivă și gestionarea stării.
## Tehnologii folosite
- **Limbaj:** Python 3.10
- **Biblioteci:**
 - random-genereaza numarul
 - json-incarcare si salvare scoruri
 - os-pentru a verifica dacă fișierul de scoruri există
- **Tools:** Git, Docker
## Cerințe sistem
- Orice Compilator/interpretor Python
- Sistem de operare: Windows/Linux
## Instalare
```bash
# Clone repository
git clone https://github.com/username/project.git
cd project
# Instalare dependențe
# Build 
Rulare
# Comandă de bază
./program --help
# Exemple de comenzi
./program add "exemplu"
./program list
Exemple de utilizare
Exemplul 1:
$ ./program comanda --option value
Output așteptat...
Exemplul 2:
$ ./program alta_comanda
Output așteptat...
38
Funcționalități implementate
[x] Funcționalitate 1 - Niveluri de dificultate (easy: 1-50, medium: 1-100, hard: 1-200)
[x] Funcționalitate 2 - Indicii după fiecare încercare (prea mare/prea mic)
[x] Funcționalitate 3 - Sistem de punctaj (mai puține încercări = punctaj mai mare)
[ ] Funcționalitate bonus - Statistici: rate de câștig, încercări medii, cel mai bun scor
Structura proiectului
project/
├── src/
│ ├── main.py 
│ ├── module1.py 
│ └── module2.py 
├── data/
│ └── example.csv 
└── tests/
 └── test_main.py 
Decizie de design
Explicați 2-3 decizii tehnice importante pe care le-ați luat: Separarea funcționalităților în funcții/Persistența scorurilor în fișier JSON
De ce ați ales această structură de date?
De ce acest algoritm și nu altul?
Cum ați rezolvat o problemă complexă?
Probleme întâlnite și soluții
Problemă: [descriere] Soluție: [cum ați rezolvat]
Problemă: [descriere] Soluție: [cum ați rezolvat]
Testare
# Cum să rulați testele
[comenzi de test]
[Descrieți ce ați testat și cum]
Docker
# Build imagine
docker build -t project-name .
# Rulare container
docker run project-name [args]
Resurse folosite
SDA- Anul 1
https://www.youtube.com/watch?v=K5KVEU3aaeQ
Licență - Nu
Contact
Pentru întrebări: email
