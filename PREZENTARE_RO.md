# Listă înlănțuită persistentă și imutabilă

## 1. Introducere

Proiectul implementează o listă înlănțuită
persistentă în Python.

Scopul este păstrarea versiunilor vechi
ale listei după fiecare modificare.

## 2. Structura de date

Lista este formată din noduri.

Fiecare nod conține:
- o valoare;
- o referință către nodul următor.

## 3. Imutabilitate

Nodurile nu pot fi modificate după creare.

Am utilizat dataclasses cu frozen=True.

## 4. Partajare structurală

La adăugarea unui element nou în față,
se creează un singur nod nou.

Acesta indică spre vechea listă.

Astfel, nodurile existente sunt reutilizate.

## 5. Funcționalități

- prepend: adăugare;
- pop_front: eliminare din față;
- contains: căutare;
- remove_first_value: eliminarea primei apariții;
- iter_values: parcurgere leneșă.

## 6. Programare funcțională

Proiectul utilizează:
- funcții pure;
- date imutabile;
- generatoare;
- funcții de ordin superior;
- aplicare parțială;
- compunerea funcțiilor;
- Result prin Ok și Err.

## 7. Testare

Am folosit pytest și Hypothesis.

Testele verifică:
- păstrarea ordinii;
- dimensiunea listei;
- imutabilitatea;
- eliminarea elementelor;
- păstrarea versiunilor vechi.

## 8. Complexitate

Adăugarea la început: O(1).

Căutarea: O(n).

Eliminarea unui element: O(n).

Parcurgerea: O(n).

## 9. Concluzie

Proiectul demonstrează aplicarea
programării funcționale asupra unei
structuri de date clasice.