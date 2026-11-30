Refaktoroinnin yhteydessä agentti huomautti mahdollisten virhetilanteiden käsittelystä. Agentti varoitti ensin, että jos `TennisGame:__init__`:ssä pelaajien nimet (`player1` ja `player2`) ovat samat, ensimmäinen pelaaja saa `_get_player`-apufunktion myötä aina pisteen, eikä toinen pelaaja koskaan voi voittaa. Tästä lisäsin `ValueError`-varoituksen.

Kysyessä agentilta, onko muuta huomioitavaa (`"Anything else?"`), agentti varoitti, että `_get_player`-funktion saadessa tuntematon nimi, `won_point` epäonnistuu antamatta hyödyllistä lisätietoa. Tähän on lisätty käyttäjälle ystävällisempi `ValueError`.

Ehdotetut muutokset olivat asiallisia. Nämä puutteet koodissa olivat tiedossa - eilen illalla kirjoittamani tulkinta oletti, että `TennisGame`-luokan tehtävänä ei ole ottaa suoraan kantaa virhetilanteisiin. Tämä oli myönnettävästi puutteellinen tulkinta, jonka agentti oikeutetusti toi esiin.

Verrattuna aiempiin kokemuksiin Build-agentin kanssa, yhteistyö Plan-agentin kanssa oli huomattavasti sujuvampaa. Tässä tilanteessa agentilta ei jäänyt mitään olennaista huomaamatta, mutta agentti ei myöskään löytänyt mitään, jota en itse olisi huomannut.

Verrattuna ihmisen antamaan palautteeseen, ihmiselle on mielestäni paljon helpompi perustella ohjelmiston suunnitteluperiaatteet ja olennaiset valinnat. Agentin konteksti-ikkunan puitteissa tämä voi ajoittain antaa palautetta ilmeisellä varmuudella, vaikka siltä puuttuisi jotain olennaista tietoa. Tällaisessa tilanteessa ihminen luonnollisesti epäröisi. 