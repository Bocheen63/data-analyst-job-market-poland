#import bibliotek
import pandas as pd
#przypisanie nazw kolumn
kolumny = ['miasto', 'firma', 'forma', 'etat', 'stawka', 'stawka_typ',
           'poziom', 'sql', 'python', 'tableau', 'power_bi', 'b2b']
#wczytanie danych
oferty = pd.read_csv('oferty.csv', header=None, names=kolumny)
#rozmiar
print(oferty.shape)
#informacje
oferty.info()
#pierwsze 5 rekordów
print(oferty.head())
#sprawdzenie pustych kolumn w rekordach
print(oferty.isna().sum())
#sprawdzenie duplikatów
print(f'liczba duplikatow: {oferty.duplicated().sum()}')
#usunięcie błędów w danych
oferty['miasto'] = oferty['miasto'].replace('Warszwa', 'Warszawa')
oferty['firma'] = oferty['firma'].replace({'AigleEngine': 'AgileEngine', 'Agile engine': 'AgileEngine', 'Oreln paczka': 'Orlen Paczka'})
oferty.loc[oferty['firma'] == 'State street', 'stawka'] = 15166
#ujednolicenie i transformacje
oferty['miasto'] = oferty['miasto'].str.strip().str.title()
oferty['firma'] = oferty['firma'].str.strip().str.title()
oferty['poziom'] = oferty['poziom'].str.strip().str.title()
formy = {'Z':'Zdalna', 'H':'Hybrydowa','S':'Stacjonarna'}
oferty['forma']=oferty['forma'].map(formy)
etat_ulamek = {'c': 1, 'p': 0.5, 't': 0.75}
etat_nazwa = {'c':'Pełny', 'p':'Pół', 't':'Trzy-czwarte'}
oferty['etat_liczba']=oferty['etat'].map(etat_ulamek)
oferty['etat']=oferty['etat'].map(etat_nazwa)
print(oferty.head())
#przeliczenie stawki
mnozniki = {'g': 168, 'd': 21, 'm': 1}
oferty['wyplata_mies'] = oferty['stawka'] * oferty['stawka_typ'].map(mnozniki) * oferty['etat_liczba']
miesieczne = oferty['stawka_typ'] == 'm'
oferty.loc[miesieczne, 'wyplata_mies'] = oferty['stawka']
oferty['stawka_godz'] = oferty['wyplata_mies'] / (168 * oferty['etat_liczba'])
print(oferty.head())
#liczba ofert w miescie
print(oferty['miasto'].value_counts())
# % zdalnej, hybrydowej, stacjonarnej
print(oferty['forma'].value_counts(normalize=True) * 100)
#liczba ofert b2b
print(oferty['b2b'].value_counts())
# % ofert z daną umiejętnością
print(oferty[['sql', 'python', 'tableau', 'power_bi']].mean() * 100)
#mediana wypłaty miesięcznej na danym poziomie
print(oferty.groupby('poziom')['wyplata_mies'].median().round(2))
#średnia stawka godzinowa na danym poziomie
print(oferty.groupby('poziom')['stawka_godz'].mean().round(2))
# % ofert bez stawki
print(oferty['stawka'].isna().mean() * 100)

#zapis do excela
do_zapisu=['miasto','firma','forma','etat','poziom', 'wyplata_mies',
    'stawka_godz','sql','python','tableau','power_bi','b2b']
oferty[do_zapisu].to_excel('oferty_czyste.xlsx', index=False, sheet_name='oferty')
