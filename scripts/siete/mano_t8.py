"""Octava tanda (semana del 16 al 22 de noviembre de 2026): respuestas a mano.
Mismo formato que mano_t7.py: por nivel, respuestas separadas por comas y sus otras formas con «=».
Ojo: una coma dentro de un nombre lo parte en dos, y cualquier respuesta con «?» se tira (limpia() de tanda6).

Las de lista oficial completan la cola con Wikidata (datos/siete/fuentes/t8/, las baja baja_tanda8.py):
municipios y ciudades de Portugal y de Andalucía, razas de perro, jugadores del Real Madrid, ríos de España,
museos y especies amenazadas (UICN: vulnerable, en peligro, en peligro crítico)."""

PREGUNTAS = {
    "tiene_capas": "Nombra algo que tenga capas",
    "se_unta": "Nombra algo que se unta",
    "toy_story": "Nombra un personaje de Toy Story",
    "forma_tonto": "Nombra una forma de decir «tonto»",
    "ciudad_portugal": "Nombra una ciudad de Portugal",
    "navegador": "Nombra un navegador de internet",
    "gimnasio": "Nombra algo que hay en un gimnasio",
}

MANO = {
"tiene_capas": {
 1: "cebolla=cebollas, lasaña=lasagna=lasagne, tarta=pastel, ogro=Shrek=los ogros, Tierra=planeta Tierra=la Tierra=planeta=planetas, atmósfera, piel, "
    "hojaldre, sándwich=sandwich, croissant=cruasán, pintura, ropa=vestirse por capas, Photoshop",
 2: "tarta de varias pisos=tarta nupcial=tarta de boda, milhojas, bizcocho=tarta de bizcocho, tarta de chocolate, lasaña de verduras, "
    "sándwich mixto, sándwich club=club sándwich, hamburguesa, Big Mac, burrito, tortitas=pila de tortitas, crepes, "
    "baklava, strudel, empanada, pastela, kebab=dürüm, wrap, "
    "repollo=col, lechuga, alcachofa, puerro, cebolleta, chalota, ajo, hinojo, col lombarda, "
    "roca=rocas, suelo=capas del suelo, terreno, montaña, glaciar, hielo, iceberg, sedimentos=estratos=roca sedimentaria, "
    "corteza terrestre=corteza, manto, núcleo, capa de ozono=ozono, troposfera, estratosfera, océano, "
    "árbol=tronco=anillos del árbol, madera=contrachapado, cartón, papel, cebolla de Shrek, "
    "pelo=capas de pelo=corte a capas=corte de pelo, maquillaje, esmalte de uñas=uñas, pintura de pared=pared, "
    "abrigo, cebolla roja, matrioska=muñecas rusas, regalo=papel de regalo, "
    "Photoshop (capas)=GIMP, Canva, Illustrator, Procreate, Figma, ",
 3: "pared=muro, edificio=casa=vivienda, cuerpo humano=cuerpo, galleta=galletas, bocadillo=bocata, helado=tarta de helado, chocolate=tableta de chocolate, aislante, techo=tejado, carretera=asfalto, colchón, edredón=nórdico, manta, cama=hacer la cama, "
    "neumático=rueda, cristal laminado=cristal blindado=vidrio laminado, chaleco antibalas, casco, "
    "piel humana=epidermis=dermis, epidermis, dermis, hipodermis, retina, ojo, cerebro=corteza cerebral, "
    "diente=esmalte dental, hueso, arteria=vena, estómago, intestino, corazón (capas)=corazón, "
    "célula=membrana, bacteria, virus, átomo=electrones=capas de electrones, sol=el Sol, estrella, Júpiter, "
    "perla, ágata, ónice, cebolla caramelizada, tiramisú, tarta Sacher, tarta de tres chocolates, tarta Selva Negra, "
    "brazo de gitano, pionono, tarta de la abuela=tarta de galletas, tarta Massini, tarta de Santiago, bizcocho de capas, "
    "trifle, parfait, mousse, Charlotte=carlota, Ópera=tarta Ópera, Dobos, crepe cake=mille crêpe, tarta arcoíris, "
    "pastel de carne, musaka=moussaka, pastel de berenjena, pastel de patata, cachopo, san jacobo, flamenquín, "
    "canelones, quesadilla, pizza, nachos, lasaña boloñesa, pastitsio, gratén=gratinado, patatas a la riojana, "
    "tortilla de patatas=tortilla, pastel de cabracho, sushi=maki, rollito de primavera, pan de molde, "
    "galleta Oreo=Oreo, Príncipe, Kit Kat=KitKat, Huesitos, Bollycao, Phoskitos, Tigretón, Twix, Mars, Snickers, "
    "barquillo, gofre, Filipinos, Kinder Bueno, Ferrero Rocher, bombón, praliné, turrón, "
    "ropa de invierno=vestirse en capas, chaqueta, forro=forro polar, plumífero, cortavientos, sudadera, "
    "cebolla de Shrek=los ogros son como cebollas, Burro? , programa=software=arquitectura de software, red=modelo OSI=OSI, TCP/IP, "
    "red neuronal=redes neuronales=deep learning, internet, aplicación=app, pastel de cumpleaños",
 4: "pirámide=pirámide de Egipto, pirámide alimentaria, pirámide de Maslow, tarta de bodas, hojaldre de Tolosa, "
    "palmera=palmera de hojaldre, napolitana, cuerno, ensaimada, pantxineta, carolina, cremaet? , "
    "torrija? , empanadilla, samosa, spanakopita, börek, gyoza? , dim sum? , xuixo, bartolillo, "
    "milhojas de Toledo, tarta de queso y membrillo, cheesecake, pastel ruso, pastel de Cierva, "
    "aluvión? , delta, dunas, acantilado, cañón=Gran Cañón, Gran Cañón del Colorado, glaciar=hielo glaciar, permafrost, nieve=manto de nieve, "
    "capa freática=acuífero, terreno de cultivo=suelo fértil, humus, compost, estalactita, coral=arrecife, concha, perla cultivada, "
    "Saturno=anillos de Saturno, Marte, Venus, la Luna, cometa, ionosfera, mesosfera, termosfera, exosfera, magnetosfera, "
    "océano=capas del océano=termoclina, lago, atmósfera solar=corona solar, fotosfera, cromosfera, "
    "vidrio de una ventana=doble acristalamiento=climalit, puerta blindada, caja fuerte, búnker, "
    "papel higiénico de 3 capas=papel higiénico, servilleta, pañuelo de papel=clínex=kleenex, cartón ondulado, "
    "neopreno=traje de neopreno, chubasquero, saco de dormir, tienda de campaña, guantes de esquí, chaleco salvavidas, "
    "pañal=pañales, compresa, tampón, mascarilla, mascarilla FFP2=FFP2, "
    "pintura al óleo=óleo, acuarela, barniz, laca, esmalte, imprimación, yeso, escayola, enlucido, "
    "cebolla morada, puerro silvestre, alcachofa de Tudela, endibia, coles de Bruselas, palmito, bambú, caña de azúcar, "
    "mazorca=maíz, plátano? , aguacate=semilla, coco, nuez, almendra, castaña, granada, "
    "nervio=mielina, médula, piel de cebolla=piel, uña, pelo=cabello, cutícula, ojo=córnea, oído, cerebro=meninges, meninges, "
    "pared arterial, pared del estómago, útero=endometrio, placenta, huevo=cáscara=clara=yema, "
    "Kinder Sorpresa=huevo Kinder, huevo de Pascua, piñata, cebolla de Ogro, Matrioska, cebolla de Kinder? , "
    "caramelo=chupachups=Chupa Chups, Jawbreaker=caramelo rompemandíbulas, chicle Boomer, Calippo, Cornetto, Magnum, "
    "tarta helada=tarta al whisky, comtesse=tarta Comtesse, sándwich de helado=corte de helado, polo Drácula=Drácula",
 5: "estratigrafía, estrato, horizonte del suelo, litosfera, astenosfera, mesosfera terrestre, núcleo externo, núcleo interno, discontinuidad de Mohorovičić=Moho, "
    "varvas, flysch=flysch de Zumaia, Zumaia, loess, sedimentos marinos, turbiditas, ágata bandeada, malaquita, ónix, "
    "nácar, cebolla de Fuentes de Ebro, cebolla de Figueres, calçot=calçots, ajo morado, chalota francesa, "
    "papel de fumar? , papiro, pergamino, palimpsesto, códice, libro=páginas, cebolla del Bierzo? , "
    "piel de toro? , armadura=armadura medieval, lorica, cota de malla, gambesón, escudo, "
    "plastilina? , chocolate de tres capas, tarta tres leches, tarta de zanahoria=carrot cake, red velvet, tarta Victoria, "
    "sándwich de tres pisos=sándwich de tres capas, croque monsieur, francesinha, pastel de nata? , bocata de calamares? , "
    "tarta de hojaldre=tarta milhojas, pithivier, galette des rois=roscón? , kouign-amann, pan de hojaldre, "
    "pastel de Belém? , sfogliatella, cannoli? , baklava turca, kunefe, tarta árabe, pastela marroquí, "
    "kartoffelsalat? , zuppa inglese, tiramisú de fresa, semifreddo, Bavarois=bavaresa, tarta Contessa, "
    "condensador, batería=pila, transistor, chip=circuito integrado, placa base=circuito impreso=PCB, oblea de silicio, "
    "panel solar, pantalla=pantalla LCD=pantalla OLED, cristal templado=protector de pantalla, "
    "OSI=modelo OSI de siete capas, capa de aplicación, capa de transporte, capa de red, capa física, "
    "arquitectura por capas, cebolla de Tor=Tor=enrutamiento cebolla, red neuronal profunda, capa oculta, "
    "tejido=tela, contrachapado marino, aglomerado, DM=tablero DM, OSB, tablero laminado, linóleo, parqué=tarima, "
    "pavimento, firme de carretera, zahorra, hormigón=hormigón armado, muro de carga, fachada ventilada, SATE, "
    "cubierta=tejado de tejas, impermeabilización, techo de pladur=pladur, aislamiento térmico, "
    "pista de atletismo, campo de fútbol (césped), pista de tenis, green de golf, "
    "pared celular, membrana plasmática, bicapa lipídica, envoltura nuclear, mitocondria, cloroplasto, "
    "epitelio, mucosa, serosa, pleura, pericardio, peritoneo, periostio, cartílago, piel de la cebolla=túnica, "
    "corteza del árbol=corteza, súber=corcho, corcho, albura, duramen, cámbium, floema, xilema, "
    "cebolla de tulipán=bulbo, bulbo, puerro=vaina, alcachofa=brácteas, piña, cono, alcachofera, "
    "bizcocho Pantera Rosa=Pantera Rosa, cuero=piel curtida, coche=carrocería=pintura del coche, Bony, Tigretón, Donettes? , Dinosaurus? , Dalky? , Petit Suisse? ",
},
"se_unta": {
 1: "mantequilla, mermelada=confitura, Nocilla, Nutella, paté, queso=queso de untar=queso crema, Philadelphia, tomate=tomate rallado, aceite=aceite de oliva, "
    "margarina, sobrasada, crema de cacahuete=mantequilla de cacahuete, hummus, crema=crema hidratante=hidratante, protector solar=crema solar, ",
 2: "foie=foie gras, mayonesa, alioli, ketchup, mostaza, guacamole, sobrasada de Mallorca, Tulipán, Flora, miel, "
    "dulce de leche, chocolate=chocolate untable, desodorante, cabello de ángel, membrillo=dulce de membrillo, crema de chocolate=crema de cacao, Lotus=crema Lotus=crema Biscoff, "
    "tapenade, pesto, salmorejo, sobrasada de cerdo negro, mantequilla de ajo=mantequilla de hierbas, paté de atún, paté de pato, "
    "pan con tomate=pa amb tomàquet, queso fresco, queso de cabra, requesón, ricotta, mascarpone, crema de queso, "
    "crema de manos, after sun=aftersun, aceite corporal, bálsamo, vaselina, pomada, ungüento, Nivea, "
    "maquillaje=base de maquillaje, pintalabios? , cacao=cacao para los labios, gel, desodorante en crema, pasta de dientes=dentífrico, "
    "Nocilla blanca, Nocilla de dos colores=Nocilla bicolor, Pralinutta? , Nutella blanca? , crema de pistacho, crema de avellanas, "
    "manteca=manteca de cerdo, zurrapa, ajo, salsa, sobao? , chorizo de untar=chorizo para untar",
 3: "tzatziki, baba ganoush=babaganoush, mutabal, muhammara, labneh, tahini=tahina, crema de almendras, crema de anacardos, "
    "mantequilla de almendra, mantequilla salada, mantequilla de Soria, mantequilla de Arzúa, ghee, manteca de cacao, manteca colorá, "
    "paté de campaña, paté de cerdo=paté de hígado, Paté La Piara=La Piara, Apis=Paté Apis, mousse de pato, rillettes, "
    "sobrassada, fuet? , butifarra de untar, morcilla de untar, queso Brie, Camembert, torta del Casar, Cabrales, queso azul, "
    "queso de Burgos, quark, cottage, Boursin, La Vaca que ríe=quesitos, El Caserío, Président, "
    "mermelada de fresa, mermelada de melocotón, mermelada de naranja amarga, mermelada de frambuesa, mermelada de higo, mermelada de tomate, "
    "confitura de leche, compota, crema pastelera, nata, chocolate derretido=chocolate fundido, sirope=sirope de arce, lemon curd, "
    "kaya, Marmite, Vegemite, Speculoos, crema de galleta, crema de turrón, crema de Kinder, Nocilla crunchy, "
    "aguacate=aguacate machacado, tostada de aguacate, puré, alioli de membrillo, salsa brava, romesco, mojo picón, "
    "allioli, mantequilla de aceite? , crema de ajo, chimichurri, sriracha, salsa barbacoa, salsa rosa, salsa César, "
    "crema solar=fotoprotector, crema antiarrugas, contorno de ojos, sérum, mascarilla, exfoliante, protector labial, "
    "Bepanthol, Hirudoid, Voltarén=Voltaren, Thrombocid, Reflex? , Fisiocrem, árnica, aloe vera, calamina, "
    "pintura de dedos? , pomada para el culito=crema del pañal, Mitosyl, Halibut, Nenuco? , "
    "cola=cola blanca, pegamento, masilla, yeso, cemento, mortero, silicona, betún, cera, abrillantador",
 4: "zurrapa de lomo, manteca colorada, sobrasada picante, 'nduja=nduja, rillette, terrina, foie micuit=mi-cuit, mousse de foie, "
    "paté de oca, paté de perdiz, paté de jabalí, paté de champiñones, paté vegetal, paté de aceitunas, olivada, "
    "crema de queso Idiazabal, queso Tetilla, queso de Cabrales, Gamonéu, Picón, Afuega'l pitu, torta de La Serena, "
    "Kiri, Tranchettes? , Philadelphia light, queso de untar con finas hierbas, queso Arzúa-Ulloa, queso Brillat-Savarin, "
    "mantequilla de cacahuete crunchy, crema de sésamo, crema de pipas de girasol, crema de coco, mantequilla de coco, "
    "mermelada de arándanos, mermelada de moras, mermelada de ciruela, mermelada de cebolla, mermelada de pimiento, chutney, "
    "cabello de ángel de Mallorca, dulce de batata, dulce de calabaza, crema de castañas, marrón glacé, "
    "fondue? , queso fundido, cheddar fundido, salsa de queso, crema de cacahuete Capitán Maní? , "
    "Bovril, Marmite británica? , Cenovis, Nutella sin aceite de palma? , Nocilla original, Cacaolat? , "
    "crema de cacao Hacendado, Choco Crema? , crema de Lacasitos? , Lotus crunchy, Speculoos de Lotus, "
    "aceite de coco, aceite de argán, aceite de almendras, manteca de karité, cold cream, linimento, bálsamo de tigre, "
    "Vicks VapoRub=Vicks, Reflex spray? , Radio Salil, Fastum, Calmatel, Dolalgial? , Synalar, Fucidine, Blastoestimulina, "
    "Lasa? , Trombocid, Bepanthene, crema de caléndula, crema de rosa mosqueta=rosa mosqueta, "
    "pasta de dientes, gel de afeitar=espuma de afeitar, cera depilatoria, crema depilatoria, tinte=tinte de pelo, gomina, cera para el pelo, "
    "autobronceador, maquillaje de fondo, corrector, colorete en crema, sombra en crema, iluminador, "
    "masa madre? , levadura? , mantequilla clarificada, roux? , huevo batido, glaseado, fondant, crema de mantequilla, ganache, "
    "betún de zapatos, cera para muebles, barniz, pintura, emulsión, imprimación, pasta de modelar, plastilina",
 5: "Kaya malaya, Biscoff spread, Ovomaltine crunchy=Ovomaltine, Nutella B-ready? , pasta de anchoas=Gentleman's Relish, "
    "brandada de bacalao=brandada, taramasalata, ezme, ajvar, lutenica, pindjur, zacusca, kajmak, smetana, crème fraîche, "
    "beurre noisette, kalamata=paté de kalamata, sobrasada de Menorca, pebrereta? , cremadina? , escalivada? , "
    "paté de cabracho, pastel de cabracho, mousse de salmón, sobrasada vegana, chorizo de untar de Zamora, "
    "picadillo? , boronía? , cojondongo? , almogrote, mojo verde, mojo rojo, ajoaceite=ajoarriero? , ajo cabañil? , "
    "turrón de Jijona=crema de Jijona, mantecado? , crema de calabaza? , dulce de leche Havanna, cajeta, arequipe, "
    "lemon curd de lima, kaya de coco, mermelada de leche, nata montada, chantilly, crema catalana? , "
    "linaza=gel de linaza? , mostaza de Dijon, mostaza antigua, mostaza de miel, salsa tártara, muhammara siria, "
    "pomada de árnica, crema de urea, Isdin, Avène, La Roche-Posay, Heliocare, Cicaplast, Eucerin, "
    "lanolina, glicerina, cera de abejas, propóleo, pasta Lassar=pasta al agua, Sudocrem, Bepanthen, Dexpanthenol, "
    "mantequilla de karité, aceite de rosa mosqueta, aceite de jojoba, sebo, ungüento de caléndula, tiger balm, "
    "mantequilla de Flandes? , mantequilla del Pas? , mantequilla de Cantabria, mantequilla de Normandía, mantequilla de Échiré",
},
"toy_story": {
 1: "Woody=el sheriff Woody=sheriff Woody, Buzz Lightyear=Buzz, Jessie, Rex, Hamm=el cerdito=el cerdo, Mr. Potato=Señor Patata=Sr. Patata=Señor Cara de Papa=Mr Potato Head, "
    "Slinky=el perro Slinky, Bo Peep=Betty=la pastora, Andy, Sid, Lotso=el oso Lotso, Forky",
 2: "Señora Patata=Mrs. Potato=Sra. Patata, los marcianitos=marcianos=aliens=los alienígenas=los extraterrestres, Perdigón=Bullseye=el caballo, "
    "Zurg=Emperador Zurg, Ken, Barbie, Stinky Pete=Pete el Apestoso=el Capataz=Capataz Apestoso, Al=Al McWhiggin=el coleccionista, "
    "Bonnie, Molly, la madre de Andy=mamá de Andy, Hannah, Scud=el perro de Sid, los soldaditos=soldados verdes=Sargento=el sargento, "
    "Gabby Gabby=Gabby, Duke Caboom, Ducky y Bunny=Ducky=Bunny, Big Baby=Bebote=el bebé grande, Trixie, Buttercup=Botoncito de Oro, Mr. Pricklepants=Señor Púas, "
    "Dolly, Chuckles, los mutantes=juguetes mutantes, Bebé Cara=Babyface=cabeza de bebé, Wheezy=Pinchito, Lenny, Rocky Gibraltar=Rocky, Etch=la pizarra mágica, "
    "Mr. Spell=Speak & Spell, el monito de los platillos=mono de los platillos=el mono, los Benson=Benson",
 3: "Pinchito, Gabby Gabby, Combat Carl=Carl el Combatiente, Sparks, Twitch, Chunk, Stretch=el pulpo morado, Ken Carson, "
    "Barbie Turista=Barbie del pasillo? , Chatter Telephone=el teléfono de juguete=teléfono parlanchín, Bookworm=el gusano de la linterna, "
    "Mr. Mike, Snake, Robot, Troll, Juguete del Buzz del pasillo=Buzz del pasillo=Buzz cinturón utilitario, Utility Belt Buzz, "
    "Tour Guide Barbie, Hockey Puck, Rocky, el Ratón de Andy? , Mini Buzz, Totoro, Kaboom=Duke Kaboom, Giggle McDimples, Bonnie Anderson, "
    "Benson, Harmony, Margaret, Bo Peep, las ovejas de Bo=Billy Goat Gruff=Billy Goat y Gruff, Bunny, Ducky, "
    "Mrs. Davis=la señora Davis, Hannah Phillips, Sid Phillips, Andy Davis, Molly Davis, Buster=el perro de Andy, Daisy, "
    "el basurero=Sid el basurero, el camión de la basura, los pájaros de Pizza Planet=Pizza Planet, "
    "Little Green Men=hombrecillos verdes, El Garra=la garra, Hannibal? , Emperor Zurg, Zurg de Andy? , Ted? , "
    "Woody's Roundup=El rodeo de Woody=Rodeo de Woody, Prospector=el Prospector, Stinky Pete el Prospector, Bullseye, "
    "Jessie la vaquera, Chuckles el payaso, Tri-Ceratops? , Trixie la triceratops, Mr Pricklepants, Peas-in-a-Pod=guisantes en vaina, "
    "Rex el dinosaurio, Ham? , el teléfono, Combat Carl Jr., los fantasmas? , Mr. Spell, Lenny los prismáticos",
 4: "pingüino Wheezy=Wheezy el pingüino, RC=Coche Teledirigido=el coche teledirigido, Robot de Sid, Babyface, Legs, Ducky (mutante), Hand-in-the-box, "
    "Frog=Rana, Rockmobile, Janie=Pterodactyl Janie, Roller Bob, Walking Car=coche andante, Sheep? , "
    "Yo-Yo, Snake y Robot, Toddle Tots, Sparks robot, Bonnie's mom=mamá de Bonnie, Lotso Huggin' Bear=Lotso Abrazos=Lotso de fresa, "
    "Daisy (la dueña de Lotso)=la dueña de Lotso, Big Baby de Daisy, Peas, Chatter, Bookworm el gusano, Twitch el insecto, Sparks el robot, "
    "Chunk el de piedra, Stretch el pulpo, Ken de Barbie, Barbie de Molly, la Señora Nesbitt=Mrs. Nesbitt, Hannah con la Señora Nesbitt, "
    "Tour Guide Barbie de la juguetería, Al's Toy Barn=La Granja de Juguetes de Al=Al's Toy Barn, el limpiador de juguetes=Geri=el restaurador, "
    "Geri, el viejo de la ajedrez=el abuelo del ajedrez, Juguete del Colegio? , Sunnyside=Guardería Sunnyside, la guardería, "
    "Benson el muñeco de ventrílocuo, los Bensons=muñecos de ventrílocuo, Combat Carl de Sid, Mini Combat Carl=Combat Carl Jr, "
    "Billy, Goat, Gruff, Giggle, Duke, Ducky, Bunny, Forky de Bonnie, Karen Beverly=Karen? , Knifey=Cuchillito, "
    "Reptillus Maximus, Mr. Evil Dr. Porkchop=Doctor Puerco Malvado=Dr. Porkchop=Dr. Cerdo Malvado, Dr. Porkchop, One-Eyed Bart=Bart el Tuerto=Bart el tuerto, "
    "Betty la tuerta=Betty el tuerto? , Wild West Woody? , Pesadilla Buzz=Nightmare Buzz, Buzz Lightyear de Lightyear, Sox=Sox el gato robot, "
    "Izzy Hawthorne=Izzy, Alisha Hawthorne=Alisha, Zurg de Lightyear, Mo Morrison=Mo, Darby Steel=Darby, Lightyear",
 5: "Combat Carl (Toy Story de terror)=Toy Story de terror, Mr. Jones, Transitron, Ron, Ripslinger? , Angel Kitty=Gatita Ángel, "
    "Reptillus, Gloria? , Old Timer? , Partysaurus Rex=Rex fiestero=Rex Fiestasaurio, Bath toys=juguetes del baño, Captain Suds, Cap'n Suds, Drips, Helga, "
    "Small Fry=Pequeñajo, Neon Buzz=Buzz de neón, Poultry Palace=Palacio de las Aves? , Toy Story Toons, Vacaciones en Hawái=Hawaiian Vacation, "
    "Pricklepants (Toy Story de terror), Mr. Potato de la gasolinera? , Kitty? , Bonnie de Toy Story 4, Gabby Gabby y sus Bensons, "
    "Antique Mall=Segunda Oportunidad=la tienda de antigüedades, Margaret la dueña de la tienda=Margaret, Harmony, la abuela de Harmony, "
    "Tinny=Tin Toy, Tin Toy=el soldadito de hojalata, Billy el bebé de Tin Toy, el teléfono de Sid? , "
    "Rocky Gibraltar el forzudo, Mr. Spell de Andy, Etch A Sketch=Etch, Tour Guide Barbie de Al, Buzz Lightyear Cinturón Multiuso=Buzz del pasillo, "
    "Utility Belt Buzz Lightyear=Buzz con cinturón, Emperador Zurg (Toy Story 2), Tour Barbie, Twitch (Toy Story 3), Pinchito el pingüino, "
    "Ugly? , Woody's Roundup Bullseye, Señor Púas=Mr. Pricklepants, Dolly (muñeca de trapo), Peas-in-a-Pod (Peatey Peatrice Peanelope)=Peatey=Peatrice=Peanelope, "
    "Bo Peep (Toy Story 4), Giggle McDimples (policía), Combat Carl (Toy Story 4), los Tres Marcianos, Duke Caboom canadiense, "
    "Star Command=Comando Estelar, Buzz Lightyear del Comando Estelar, XR=XR robot? , Mira Nova, Booster, Commander Nebula=Comandante Nébula, "
    "Warp Darkmatter, Grubs? , Agent Z? , Buzz Lightyear: la película, Spacey? , LGM=Little Green Men de Star Command"
},
"forma_tonto": {
 1: "bobo=boba, idiota, imbécil, estúpido=estúpida, tonto=tonta, gilipollas, memo=mema, subnormal, lerdo=lerda, burro=burra, "
    "tontaco=tontaca=tontaina, pringado=pringada, pardillo=pardilla, payaso=payasa, zoquete, ",
 2: "tontorrón=tontorrona, tontito=tontita, tontolaba=tontolaba, tonto del culo=tonto del bote, tonto del haba, "
    "cretino=cretina, mongolo? , capullo=capulla, panoli, pánfilo=pánfila, bobalicón=bobalicona, simple, corto=corto de luces=cortito, "
    "lento, merluzo=merluza, besugo, ceporro=ceporra, cenutrio=cenutria, borrico=borrica, asno, mulo, tarugo, "
    "melón, cabeza hueca, cabeza de chorlito, cabestro, papanatas, mentecato=mentecata, majadero=majadera, "
    "zopenco=zopenca, mendrugo, alcornoque, berzotas, bobo de remate, ganso=gansa, paleto=paleta, "
    "tolai, tontopolla=tontopollas, tontolculo, lelo=lela, alelado=alelada, atontado=atontada, "
    "inútil, torpe, negado=negada, cortito de mente=cortita, más tonto que hecho de encargo, "
    "pavo=pava, panoli, gaznápiro, julandrón? , estulto, necio=necia, simplón=simplona, primo=prima, pringao, "
    "flipado? , cebollo? , melón, cazurro=cazurra, ",
 3: "ababol, abrazafarolas, adoquín, alcornoque, atontao, babieca, badulaque, baboso, bodoque, bolo? , "
    "botarate, bucéfalo, cabezabuque=cabeza de buque, cabezón, cacho carne=cacho de carne, calabaza, cansino, cantamañanas, "
    "cebollino, ceporro, chalado, chiflado? , cenizo? , ciruelo, cuadrúpedo, energúmeno, estólido, fantoche, gamberro? , "
    "gañán, gaznápiro, gilí, gili=gilipuertas, gilipuertas, ganapán, garrulo, lechuga? , lila, lumbrera (con ironía)=lumbrera, "
    "majareta, mamarracho, mameluco, mastuerzo, mazorca? , melón, melindres? , membrillo, memo, mendrugo, "
    "merluzo, mequetrefe, morón=moron, mostrenco, ñoño? , obtuso, orate, palurdo, pánfilo, papafrita, papamoscas, "
    "pasmarote, pasmado, patán, pavisoso, pazguato, pelele, pelanas, pelagatos? , pendejo, pelotudo, boludo, "
    "percebe, pinchauvas, piltrafa? , pollino, pringao, pusilánime? , tarado, tontainas, tontucio, tontuelo, "
    "tuercebotas, zampabollos, zángano? , zarrapastroso? , zopenco, zote, zoquete, zángano, "
    "mongui=mongolo, retrasado, cortito, cortico, lentorro, pavo, pavito, cateto, palurdo, bobo de Coria=el bobo de Coria, "
    "más tonto que Abundio=Abundio, tonto de capirote, tonto de remate, tonto a las tres=tonto a las tres de la tarde, "
    "tonto perdido, tonto de baba, tonto de los cojones, tonto de la cabeza, cabeza de alcornoque, cabeza de serrín, "
    "cabeza de mosquito, cerebro de mosquito, cerebro de guisante, sin luces=pocas luces, corto de entendederas, ",
 4: "ganso, bobolón, bobales, pasmao, alelao, empanado=empanada, empanao, despistado? , atontolinado=atontolinada, "
    "bobo de solemnidad, tontolapolla, gilipichas, gilipó, gilipolla, gilipollas integral, mongolito? , "
    "tonto los cojones, tontolhaba, tontito perdido, ceporrete? , zoquetón, cazurro, pelmazo? , pelma? , "
    "bobito, tontín, tontuno, sieso? , panfli, boniato, nabo, berenjena? , berzas, calabacín? , pepino? , "
    "merlucillo, besuguito, acémila, cernícalo, chorlito, mochuelo? , ganso, percebe, pulpo? , atún, "
    "cebollón, lenteja? , garbanzo? , patata? , nabo, rábano? , melonazo, calabacino? , melón con patas, "
    "ladrillo? , ladrillazo? , adoquín, piedra, tocho, mueble=mueble bar? , florero, paquete, pegote? , "
    "ninot, monigote, pelele, títere, peón? , borrego, oveja? , cabestro, buey, jumento, pollino, rucio, "
    "alma de cántaro, alma cándida, cándido, inocente, ingenuo, lila, simple, simplote, primo, panoli, "
    "pringadete? , pringadillo? , pardillete? , pazguatón? , memo perdido, mema perdida, tonto de nacimiento, "
    "julai, julandrón? , tolili, tontolaba, tontopollas, lerdo de remate, lerdito, torpón, patoso, manazas, "
    "zopenco de manual, lumbreras, Einstein (con ironía)=Einstein, genio (con ironía)=genio, listillo? , "
    "tontaina, tontilán? , gaznápiro, Homer Simpson? , Ralph Wiggum? , Patricio=Patricio Estrella, Goofy? , Dory? , Mr. Bean? ",
 5: "abobado, abombado, aboyado? , abrazafarolas, abraza farolas, aguafiestas? , alcachofa? , alfeñique? , "
    "anormal, apollardado, asnático, atolondrado, atortolado? , azotacalles? , babosillo, bambarria, bausán, berzotas, bigardo, "
    "bocabuzón, bocachancla, bocazas? , bodrio, bolonio, bucéfalo, cabeza de chorlito, cagalindes, calandrajo, calientahielos, "
    "calzonazos? , camastrón, cansalmas, cantamisas, carapapa, cascaciruelas, cebollón, cenacho, cenizo, cernícalo, chafandín, "
    "chiquilicuatre, chirimbaina, chisgarabís, chupacirios? , ciruelo, comemierda, cretino, cuentista? , culopollo, "
    "fantoche, gandul? , ganso, gaznápiro, gilí, gualtrapa, guarro? , huevón, jumento, lechuguino, lerdo, lechón, "
    "lila, lirondo, lumbreras, majadero, malandrín, mamacallos, mameluco, mamporrero, mangurrián, mascachapas, "
    "mastuerzo, meapilas, melón, mendrugo, mentecato, mequetrefe, merluzo, metepatas, mindundi, morlaco, "
    "morroestufa, muerdesartenes, orate, pagafantas? , palurdo, pamplinas, panarra, papanatas, papirote, "
    "pardillo, pasmarote, pataliebre, pavisoso, pazguato, peinabombillas, pelagallos, pelanas, pelele, pelma, "
    "percebe, perroflauta? , pichabrava? , pinchauvas, pintamonas, piojoso, pitañoso, pocasluces, pollopera, "
    "rastrapajo, robaperas, sabandija? , sacamuelas, saltabardales, sinsorgo, sonso=zonzo, sopenco, tarado, "
    "tarambana, tarugo, tontaina, tontucio, tragaldabas, tuercebotas, vainazas, verraco? , vivalavirgen, zamacuco, "
    "zambombo, zampabollos, zángano, zarrapastroso, zascandil, zoquete, zote, zurcefrenillos, "
    "tontolculo, tonto de pelotas, longui=longuis=hacerse el longuis, bobales, cazurro, ganso, jilipollas, "
    "boludo, pelotudo, pendejo, menso=mensa, baboso=babosa, tarado=tarada, huevón=weón=gil, gil, sonso, opa, "
    "tontolhaba, tontopijo? , borde? , tontiloco, mamón? , memez? , pajarraco? , bodoque, tontarra, tontarrón, "
    "mongoloide, cretinoide? , troglodita, cavernícola, neandertal, primate, mono? , gorila? , orangután? , "
    "boniato, ababol, cucurbitáceo? , calabazón, cenutrio de manual, idiota perdido, imbécil profundo, "
    "tontaco del bote, tonto del to=tonto del to'=tonto de to, cortito de mollera, flojo de mollera, falto=falto de luces"
},
"ciudad_portugal": {
 1: "Lisboa=Lisbon, Oporto=Porto",
 2: "Coímbra=Coimbra, Braga, Faro, Aveiro, Sintra, Cascais=Cascaes, Funchal, Fátima, Albufeira, Lagos, Nazaré, Évora, Guimarães, Setúbal, Viana do Castelo, Vila Nova de Gaia=Gaia",
 3: "Leiría=Leiria, Viseo=Viseu, Braganza=Bragança, Valença=Valença do Minho, Chaves, Elvas, Tavira, Portimão, Óbidos, Peniche, Ericeira, Estoril, Costa da Caparica, Vilamoura, "
    "Figueira da Foz, Tomar, Matosinhos, Póvoa de Varzim, Espinho, Amarante, Ponte de Lima, Mafra, Almada, Amadora, Oeiras, Loulé, Quarteira, Olhão, Sagres, "
    "Vila Real de Santo António=Villarreal de San Antonio, Monsaraz, Marvão, Castelo Branco, Guarda, Covilhã=Covillana, Lamego, Régua=Peso da Régua, Pinhão, "
    "Ponta Delgada, Angra do Heroísmo, Horta, Madeira? , Comporta, Sesimbra, Caldas da Rainha, Alcobaça, Batalha, Ourém, Barcelos, Santarém, Beja, Portalegre, Vila Real, Miranda do Douro=Miranda de Duero",
},
"navegador": {
 1: "Google Chrome=Chrome=Google, Safari, Mozilla Firefox=Firefox=Mozilla, Microsoft Edge=Edge, Opera, Internet Explorer=Explorer=IE",
 2: "Brave, Opera GX, Samsung Internet=navegador de Samsung, DuckDuckGo, Tor=Tor Browser=navegador Tor, Vivaldi, Chromium, "
    "Arc=Arc Browser, Netscape=Netscape Navigator, Yandex=Yandex Browser, UC Browser, Mi Browser=navegador de Xiaomi, "
    "Opera Mini, Firefox Focus, Ecosia, Google Chrome Canary=Chrome Canary, Safari Technology Preview, Edge Chromium",
 3: "Maxthon, Puffin, Dolphin=Dolphin Browser, Silk=Amazon Silk, Pale Moon, Waterfox, LibreWolf, SeaMonkey, "
    "Konqueror, Epiphany=GNOME Web, Midori, Lynx, Mosaic=NCSA Mosaic, Flock, Comet, Atlas=ChatGPT Atlas, Dia=Dia Browser, Perplexity Comet, "
    "Kiwi Browser=Kiwi, Huawei Browser=navegador de Huawei, QQ Browser, Sogou, 360 Secure Browser=360 Browser, Baidu Browser, "
    "Avast Secure Browser, AVG Secure Browser, Torch, Iron=SRWare Iron, Cent Browser, Comodo Dragon, Epic Privacy Browser, "
    "Orion, Sidekick, Mullvad Browser, Floorp, Zen Browser=Zen, Ladybird, Falkon, qutebrowser, Min, Beaker, "
    "Opera Neon, Opera Touch, Aloha Browser, Ghostery, Startpage? , Microsoft Bing? , Cốc Cốc=Coc Coc, Whale=Naver Whale, "
    "Firefox Nightly, Firefox Developer Edition, Chrome Beta, Edge Dev, Internet Explorer 6=IE6, Netscape Communicator",
 4: "Amaya, Arachne, Camino, Dillo, ELinks, Links, w3m, Galeon, K-Meleon, OmniWeb, iCab, Shiira, Sleipnir, "
    "Mosaic Netscape, Cello, Erwise, ViolaWWW, WorldWideWeb=Nexus, MacWWW, Samba? , Lunascape, Avant Browser, Slim Browser, "
    "Polarity, Otter Browser, Basilisk, K-Ninja? , Arora, Rekonq, NetSurf, Surf, Luakit, Vimb, Nyxt, Netscape 9, "
    "Opera Presto, Opera Coast, Opera Crypto Browser, Yandex Lite, Mint Browser, Via Browser, Bromite, Cromite, Vanadium, "
    "Fennec, IceCat=GNU IceCat, Iceweasel, Mercury, CM Browser, Ghostery Dawn, Puffin TV, Tizen Browser, PlayStation Browser? , "
    "Nintendo Internet Browser? , Kindle Experimental Browser, Steam Browser? , Wolvic, Firefox Reality, Oculus Browser=Meta Quest Browser, "
    "Blackberry Browser, Nokia Browser, Windows Phone IE? , Obigo, Openwave, NetFront, Skyfire, Bolt, Teashark, Ninesky"
},
"gimnasio": {
 1: "pesas, mancuernas, cinta de correr=cinta=máquina de correr, bicicleta estática=bici estática=bicicleta, máquinas=máquinas de pesas, espejo=espejos, "
    "vestuario=vestuarios, ducha=duchas, banco=banco de pesas, barra=barras, discos, esterilla=esterillas=colchoneta, monitor=entrenador personal=entrenador, "
    "elíptica, toalla, taquilla=taquillas, gente=gente musculada, música",
 2: "remo=máquina de remo, step, bicis de spinning=spinning=sala de spinning, sauna, piscina, jacuzzi, baño turco, recepción, tornos, "
    "press de banca=banco de press, rack=jaula de sentadillas=rack de sentadillas, multipower, poleas=polea, prensa=prensa de piernas, "
    "kettlebell=kettlebells=pesa rusa, balón medicinal=balón=fitball, fitball, TRX, gomas=bandas elásticas, comba=cuerda de saltar, "
    "sala de clases=clases dirigidas=clases, zumba, body pump, yoga, pilates, crossfit, boxeo=saco de boxeo, saco, guantes, "
    "fuente=fuente de agua, máquina de agua, máquina de proteínas=batidos de proteínas=proteína=batido=batidos, máquina expendedora, "
    "báscula, secador, tablón de anuncios, reloj, cronómetro, tiza=magnesio, cinturón de levantamiento=cinturón, "
    "socorrista, sudor, olor a sudor, bebidas isotónicas=isotónica, Aquarius, botella de agua=botella, "
    "musculitos=cachas=mazados, chicas de mallas=mallas, ropa deportiva, zapatillas, auriculares, móvil, selfies=gente haciéndose fotos, "
    "dominadas=barra de dominadas, paralelas, espalderas, abdominales=banco de abdominales, máquina de abdominales, "
    "hiperextensiones, bicicleta reclinada, escaladora, stepper, cuerdas de batalla=battle ropes=cuerdas=cuerda, cajón=cajón pliométrico, "
    "pista, ring, tatami, sala de musculación=musculación, zona de peso libre=peso libre, zona de cardio=cardio, "
    "aire acondicionado, ventiladores, pantallas=televisores=teles",
 3: "barra Z=barra EZ, barra olímpica, barra hexagonal, discos bumper=bumper, topes=cierres=presillas, soporte de mancuernas, "
    "máquina Smith, cruce de poleas=polea cruzada, jalón al pecho=jalón, remo en polea, máquina de remo sentado, peck deck=contractora=máquina de pectorales, "
    "extensión de cuádriceps=máquina de cuádriceps, curl femoral=máquina de femoral, hack squat=sentadilla hack, máquina de gemelos, "
    "abductores=máquina de abductores, aductores=máquina de aductores, hip thrust=máquina de hip thrust, glúteo=máquina de glúteo, "
    "press militar, máquina de hombro, máquina de bíceps=banco Scott, banco Scott, fondos=máquina de fondos, banco declinado, banco inclinado, "
    "rueda de abdominales=rueda, foam roller=rodillo, bosu, plataforma vibratoria, slam ball, wall ball, sandbag, trineo=sled, "
    "airbike=assault bike=bici de aire, SkiErg, cinta curva, escalera mecánica=escalera infinita, máquina de escaleras, "
    "lastre, chaleco lastrado, muñequeras, rodilleras, straps=correas, guantes de gimnasio, calleras, "
    "spray desinfectante=desinfectante, papel=rollo de papel, bayeta, gel hidroalcohólico, ",
 4: "GHD, landmine=mina, péndulo, prensa inclinada, prensa horizontal, belt squat, máquina de pull-over=pullover, reverse hyper, "
    "polea al pie=polea baja, polea alta, cable, agarres=agarre de triángulo=triángulo, cuerda de tríceps, maneral, tobillera de polea, "
    "TRX de pared, anillas, espaldera sueca, plinto, potro, colchonetas de salto, cama elástica=jumping, minitramp, "
    "rueda de hámster? , barra de ballet=barra de pilates, reformer=máquina de pilates, cadillac, aros de pilates=aro, "
    "bloque de yoga=ladrillo de yoga, cinta de yoga, bolster, discos deslizantes, step de aeróbic, mancuernas de vinilo, "
    "pesas tobilleras=tobilleras, chaleco de peso, saco de arena, saco de boxeo de pie, pera de boxeo=pera, manoplas, paos, "
    "cuerda de escalar, rocódromo, pared de escalada, piscina climatizada, solárium, cabina de rayos UVA=rayos UVA, "
    "baño de hielo=bañera de hielo, crioterapia, presoterapia, fisioterapeuta=fisio, nutricionista, masajista, "
    "tienda de suplementos=suplementos, creatina, preentreno, barritas=barritas de proteínas, BCAA, "
    "aparcabicis, parking, cafetería, guardería=ludoteca, zona de estiramientos=estiramientos, sala de ciclo indoor, "
    "pulsómetro, InBody=báscula de bioimpedancia, plicómetro, espejo de cuerpo entero, altavoces, megafonía, "
    "candado, llave de taquilla, pulsera de acceso=pulsera, tarjeta de socio=carnet, app del gimnasio, cuota, matrícula",
 5: "máquina de cuádriceps sissy=sissy squat, máquina de tibiales, Nordic bench=banco de nórdicos, Jefferson? , Viking press, "
    "máquina de dorsal en V, remo T=T-bar, remo Pendlay? , barra safety=safety bar, barra cambered, barra trap, barra suiza=barra multiagarre, "
    "monolift, cadenas=cadenas de levantamiento, bandas de resistencia de powerlifting, plataforma de halterofilia=tarima de halterofilia, "
    "eleiko, discos de calibración, discos de fraccionamiento=discos pequeños, mancuernas ajustables, rack de kettlebells, "
    "clubbells=mazas indias, mazas persas=meels, steel mace=maza de acero, battle rope anclaje, yoke, atlas stones=piedras de atlas, "
    "neumático=rueda de tractor, martillo=mazo, cajón de saltos de foam, escalera de agilidad, conos, vallas, paracaídas de velocidad, "
    "VersaClimber, Jacob's Ladder, Curve, Concept2, Rogue, Technogym, Life Fitness, Matrix, Hammer Strength, BH Fitness, Precor, "
    "Keiser, Peloton, Freemotion, Panatta, Nautilus, Cybex, Bowflex, Eleiko, Hoist, Gym80, "
    "hammam, sala de vapor, pediluvio, piscina de chorros, flotarium, cabina de infrarrojos, tumbonas, "
    "sala de boxeo, octágono, jaula de MMA, tatami de jiu-jitsu, dojo, sala de cycling, sala de HIIT, box de crossfit=box, "
    "pizarra de WOD=pizarra, WOD, AMRAP? , timer de crossfit=reloj de intervalos, campana? , gong? , "
    "gimnasio low cost=Basic-Fit, McFit, Altafit, VivaGym, Holmes Place, Anytime Fitness, Go Fit, Dreamfit, Synergym, Supera, Metropolitan, "
    "personaje que grita al levantar=gritos, el que no limpia la máquina, el que usa el móvil en la máquina, el abuelo de la cinta, "
    "el que no recoge los discos=discos tirados, chándal? , mallas de colores, top deportivo, camiseta de tirantes, cadena de oro? "
},
}

MANO.update({
"tiene_velas": {
 1: "tarta de cumpleaños=tarta=pastel de cumpleaños=pastel, barco=barco de vela, velero, iglesia, molino=molino de viento, cumpleaños, tarta de Santiago",
 2: "catamarán, goleta, carabela, galeón, fragata, bergantín, yate, barco pirata, Perla Negra, windsurf=tabla de windsurf, kitesurf, "
    "altar, misa, procesión=Semana Santa, cementerio, Día de Difuntos=Todos los Santos, mesa de Navidad=Navidad, corona de Adviento, menorá=candelabro judío=Janucá, "
    "candelabro, candelero, palmatoria, farol, cena romántica=cena, bañera=baño relajante, spa, iglesia gótica, catedral, capilla, ermita, "
    "tarta de boda, torta, cupcake=magdalena, quinceañera=quince años, velatorio=funeral, ouija, sesión de espiritismo=espiritismo, ritual, bruja, "
    "mocos=niño con velas, nariz=nariz con velas, Halloween=calabaza, linterna de calabaza, pastel de aniversario, apagón=corte de luz, "
    "trirreme, drakkar=barco vikingo, junco chino=junco, dhow, falúa, falucho, laúd, balandro, cúter, ketch, queche, yola, patín de vela=patín catalán, Optimist, "
    "Santa María, La Pinta, La Niña, Elcano=Juan Sebastián Elcano, Titanic? , Mayflower, Victoria (nao)=nao Victoria, nao, coca, carraca, clíper",
 3: "molino de La Mancha=molinos de don Quijote, molino de Consuegra, molino holandés, aerogenerador=molino eólico? , velomóvil? , carro de vela, "
    "parapente? , ala delta? , cometa? , globo? , barco de papel, maqueta de barco, barco en una botella, Lego (barco pirata), "
    "lámpara de aceite=candil, quinqué, lámpara=lámpara de velas, araña=lámpara de araña, chandelier, portavelas, fanal, linterna de papel, farolillo, "
    "aromaterapia, masaje, yoga, meditación, cena de San Valentín=San Valentín, restaurante romántico, terraza, picnic, "
    "Diwali, Hanukkah, Día de Muertos=altar de muertos, Shabat, Candelaria=la Candelaria, Pascua=vigilia pascual, cirio pascual, Domingo de Ramos? , "
    "bautizo, primera comunión=comunión, boda, funeral, entierro, tumba, nicho, panteón, ofrenda, santuario, cueva de Lourdes=Lourdes, Fátima, "
    "templo budista=templo, pagoda, mezquita? , sinagoga, monasterio, convento, abadía, sacristía, ánimas=Noche de Ánimas, "
    "tren de vela? , pastel de bodas, carrot cake? , tarta de queso? , muffin, donut con vela, cupcake de cumpleaños, "
    "Harry Potter (Gran Comedor)=Gran Comedor=Hogwarts=Harry Potter, Lumière=La Bella y la Bestia, el fantasma de la ópera, Drácula, castillo encantado, mansión encantada, "
    "noche de San Juan=San Juan, verbena, fiesta, cena de Nochebuena=Nochebuena, árbol de Navidad (antiguo), belén, "
    "Sacré-Cœur, Notre Dame, Santiago de Compostela=catedral de Santiago, Sagrada Familia, Montserrat, Covadonga, El Rocío=Virgen del Rocío, "
    "submarino a vela? , balsa, kon-tiki=Kon-Tiki, piragua polinesia, trimarán, pesquero de vela, galera, barco de guerra antiguo, buque escuela, Juan Sebastián de Elcano (buque)",
 4: "vela (del velero)=vela mayor, foque, génova, spinnaker=espinaquer, mesana, trinquete, gavia, juanete, cangreja, latina, vela cuadra=vela cuadrada, "
    "molino de viento de Mallorca, molino de Campo de Criptana=Campo de Criptana, molinos de Kinderdijk=Kinderdijk, Don Quijote=Quijote, "
    "barco de Playmobil, Optimist de vela ligera, Laser, 470, Finn, Nacra 17, America's Cup=Copa América, Volvo Ocean Race=The Ocean Race, "
    "barco de Astérix? , Going Merry, Thousand Sunny=Sunny, Holandés Errante=el Holandés Errante, Venganza de la Reina Ana, HMS Victory, Cutty Sark, Endurance? , Bounty, "
    "velomar? , catamarán de playa, hidropedal? , tabla de vela, wingfoil=wing, landyacht=carro a vela, iceboat=barco de hielo, "
    "ofrenda floral, ofrenda de velas, Virgen=imagen de la Virgen, santo=imagen de un santo, exvoto, cirio, vela votiva, lamparilla=mariposa (vela)=mariposas, "
    "tarta de primera comunión, tarta de cumpleaños de 18=18 cumpleaños, tarta Fondant, tarta de la abuela, pastel de chocolate, "
    "cena con velas, baño con velas, habitación de hotel romántica, propuesta de matrimonio=pedida de mano, "
    "mesa de restaurante italiano, pizzería? , bar de vinos, bodega, cueva, sótano, mina? , pirámide? , pasadizo secreto, mazmorra, "
    "fantasma? , sesión de ouija, tablero de ouija, pentagrama, círculo de velas, misa negra, aquelarre, santería, vudú, "
    "Diwali (lámparas diya)=diya, Kwanzaa=kinara, Santa Lucía=corona de Santa Lucía, Adviento, Candelaria (2 de febrero), Hanukkah (Janucá), "
    "nariz de un niño=niño con mocos, Chipi Chipi? , velas de mocos=velas",
 5: "lugre, polacra, jabeque, tartana, místico, falucho, pailebote, corbeta, navío de línea, urca, bergantín goleta, fragata de tres palos, "
    "barca de mitjana, llaut=llaüt, gamela, dorna, traíña? , trainera? , gabarra? , sampán, felucca=faluca, proa, catamarán hawaiano=waka, "
    "Victoria de Magallanes, Galeón de Manila=Nao de China, Galeón San José, Nuestra Señora de Atocha=Atocha, La Bounty, Black Pearl, Queen Anne's Revenge, "
    "Argo=la nave Argo, barco de Ulises, barco de Simbad, Nautilus? , barco de los Piratas del Caribe, barco de Peter Pan=Jolly Roger, barco del Capitán Garfio, "
    "molino de Alcázar de San Juan, molino de Mota del Cuervo, molinos de Mykonos=Mykonos, molino de Montmartre=Moulin Rouge, Moulin de la Galette, "
    "Hanukiá=hanukiya, menorá de siete brazos, tenebrario, candelabro de Hanukkah, kinara, diya, luminaria, farolito, linterna de San Martín, "
    "Día de las Velitas=Noche de las Velitas, Santa Lucía de Suecia, Noche de los Faroles? , Loy Krathong, Festival de las linternas? , Obon=Bon, Tōrō nagashi, "
    "Candlemas, Chandeleur, la Candelaria de Tenerife=Candelaria (Tenerife), procesión de las velas de Fátima=Fátima de noche, Taizé, Vela de Santa Cruz? , "
    "monumento del Jueves Santo=monumento, Tenebrae=oficio de tinieblas, Vigilia Pascual, tumba del soldado desconocido, Panteón de Hombres Ilustres, "
    "baño de luna? , sesión de tarot=tarot, ritual de año nuevo, ritual de San Juan, mesa de espiritismo, cámara mortuoria, capilla ardiente"
},
"no_microondas": {
 1: "tenedor=tenedores, cuchara=cucharas, cuchillo, metal=algo de metal=cosas de metal, papel de aluminio=papel albal=albal=aluminio, huevo=huevo con cáscara=huevos, "
    "móvil=teléfono, lata=latas, cubiertos, olla=cacerola, sartén, tupper de metal, gato=un gato, animal=mascota, perro",
 2: "plato con borde dorado=plato con dorado=vajilla con oro=plato con bordes dorados, tupper=tupperware=táper de plástico, plástico, bandeja de aluminio, "
    "bolsa de plástico, film transparente? , papel de periódico=periódico, bolsa de papel, envase de poliestireno=porexpán=corcho blanco=poliestireno, "
    "vaso de plástico, botella de plástico, botella cerrada=botella, tarro cerrado=bote de cristal cerrado=tarro, frasco con tapa, termo, taza térmica, "
    "agua sola=agua? , uvas=uva, salchicha entera? , salsa de tomate sin tapar=tomate, leche materna? , biberón? , "
    "ordenador=portátil, tablet=tableta, mando=mando de la tele, pilas=pila, batería, auriculares, reloj=reloj de pulsera, joyas=anillo=pendientes=pulsera=collar, "
    "llaves=llave, dinero=monedas=billetes, tarjeta de crédito=tarjeta, CD=DVD, cámara, bombilla, mechero=encendedor, cerillas, "
    "ropa, calcetines? , zapatos, peluche, juguete, libro, papel? , cuaderno, bolígrafo, lápiz? , "
    "huevo cocido=huevo duro, huevos duros, pimientos picantes=guindillas=chiles, ají, chile, guindilla, "
    "aceite=aceite hirviendo, mantequilla sin tapar? , palomitas sin bolsa? , pan? , pizza? , chicle, golosinas? , "
    "persona=un bebé=bebé=la mano=tu cabeza=cabeza, hamster=pájaro=pez, comida en lata, olla exprés, cafetera italiana=cafetera moka=cafetera de metal, "
    "jarra de metal, bandeja de horno=bandeja metálica, rejilla, parrilla, papel de horno con grapas? , grapas=bolsa con grapa, clip, alambre, pajita metálica",
 3: "taza con dibujos metálicos=taza con oro=taza con borde dorado, porcelana con oro, cristal fino=copa de cristal=copa, cristal de Bohemia, vaso de vidrio fino, "
    "cerámica pintada? , barro=cazuela de barro? , madera=tabla de madera=cuchara de madera=bol de madera, bambú=vaporera de bambú, mimbre=cesta, "
    "caja de comida china=cajita de comida china=caja de comida para llevar con asa, cartón con asa metálica, caja de pizza? , vaso de papel=vaso de café para llevar, "
    "envase de yogur=yogur, envase de margarina? , bandeja de corcho=bandeja de carne=bandeja de porexpán, tetrabrik=brik=cartón de leche=brick, "
    "tupper viejo=tupper rayado, tupper sin el símbolo de microondas, plástico negro, bolsa de congelados? , bolsa zip=bolsa hermética? , "
    "termómetro de mercurio=termómetro, ollas con asas metálicas, cazo de acero=cazo, wok, molde de metal, molde de silicona? , tenedor de plástico? , "
    "papel de cocina reciclado? , servilleta de papel con dibujos? , cartón reciclado, papel kraft, sobre, carta, "
    "uvas (hacen plasma)=plasma, uva partida, pimiento entero? , patata sin pinchar=patata=patata entera, salchicha sin pinchar, tomate entero? , "
    "yema de huevo=huevo frito? , huevo escalfado? , castañas sin cortar=castañas, nueces? , "
    "brócoli? , zanahorias (chispas)=zanahoria, kale=col rizada, espinacas? , judías verdes? , "
    "carne congelada? , pollo crudo? , pescado crudo? , leche de fórmula? , miel? , "
    "nada=el microondas vacío=microondas vacío=encenderlo vacío, otro microondas=un microondas, "
    "sujetador con aros=sujetador=aros, zapatillas con hierro? , gafas=gafas de sol, lentillas, dentadura postiza, piercing, implante? , marcapasos, "
    "tarjeta del metro=bono de transporte=abono, DNI, pasaporte, tique=ticket=recibo de papel térmico? , billete de lotería? , "
    "esponja seca=esponja, estropajo de metal=estropajo, bayeta? , trapo? , toalla? , "
    "cigarro=tabaco, vapeador=vaper=cigarrillo electrónico, mechero de gasolina=Zippo, bote de spray=spray=aerosol, laca, desodorante en spray, "
    "pintura, pegamento, disolvente, gasolina, alcohol=alcohol de 96, quitaesmalte, perfume, colonia",
 4: "plato de melamina=melamina, vajilla de Duralex? , Pyrex? , vajilla de cristal templado? , Le Creuset=olla de hierro fundido=hierro fundido, cobre=cazo de cobre, "
    "cuencos de acero inoxidable=acero inoxidable=bol de acero, cubitera, coctelera, abrelatas, sacacorchos, pelador, rallador, colador metálico, batidor de varillas=varillas, "
    "tenedor de postre, cucharilla, palillos metálicos, pinzas de cocina, termómetro de cocina, cuchillo jamonero, tijeras, "
    "papel de aluminio arrugado=bola de papel albal, papel de plata=envoltorio de chocolate=papel de chocolatina, envoltorio de Kinder, Ferrero Rocher, "
    "tazas con mensajes metálicos, taza de Starbucks reutilizable, vaso de Starbucks, termo de acero=Stanley=vaso Stanley, botella de acero=Chilly's=botella térmica, "
    "fiambrera de metal=tartera, táper de vidrio con tapa de clip? , bote de mermelada con tapa, bote de garbanzos, tarro de Nocilla, lata de refresco, lata de atún, "
    "Thermomix? , batidora=batidora de mano, minipimer, tostadora, plancha, secador=secador de pelo, plancha del pelo, rizador, maquinilla de afeitar, "
    "cepillo de dientes eléctrico, Tamagotchi, Game Boy, Nintendo Switch=Switch, PlayStation, mando de la Play, Kindle=libro electrónico, smartwatch, Apple Watch, AirPods, "
    "power bank=batería externa, cargador, cable, ratón, teclado, USB=pendrive, disco duro, tarjeta SD, chip, router, "
    "linterna, radio, walkie=walkie-talkie, cámara de fotos, cámara GoPro=GoPro, dron, "
    "Pokémon? , Tamagotchi (vivo)? , Furby, Tickle Me Elmo? , muñeca, Barbie, Lego, Playmobil, cochecito=coche de juguete, "
    "huevo de Pascua? , huevo de codorniz, huevo Kinder=Kinder Sorpresa (por el juguete), gnocchi? , mortadela? , "
    "agua en un vaso liso (sobrecalentamiento)=agua en taza sin cuchara, café recalentado? , "
    "jabón=pastilla de jabón, vela=velas, cera, plastilina, slime, Blandiblub, papel pintado? , "
    "planta=maceta, flores, tierra? , piedra? , imán=imanes, lámina de oro=pan de oro, bisutería, reloj de bolsillo, brújula",
 5: "papel de aluminio en trozos pequeños? , platos de la abuela con filo dorado=vajilla de la abuela, vajilla de Sargadelos? , porcelana de Limoges, Bidasoa=vajilla Bidasoa, Pontesa, "
    "cristal de Murano, cristal de La Granja, copa de Riedel, vasos de Arcopal? , Tupperware vintage, fiambrera de los años 80, termo de los 90, "
    "envase de comida china con asa de alambre=takeout box, caja de noodles, cartón de leche con capa de aluminio, Tetra Pak, bolsa de patatas fritas=bolsa de snacks, "
    "envoltorio de chicle, papel de magdalena con aluminio, cápsula de café=cápsula de Nespresso=cápsulas, cápsula de aluminio, tapa de yogur, "
    "bolsa de palomitas usada? , bolsa de té con grapa=bolsita de té con grapa, saquito de té, brick de vino, botella de cava=cava=champán, botella de vino, "
    "spray de cocina? , sifón, bombona=bombona de butano, cartucho de gas, encendedor de cocina, mecha, bengala, petardo, cohete, "
    "nitrógeno líquido? , hielo seco, CO₂? , termómetro digital, pulsioxímetro, audífono, implante coclear, dentadura con metal, ortodoncia=brackets, "
    "Cubo de Rubik? , canicas de metal, fichas de dominó? , dados? , cartas? , Monopoly? , "
    "insectos? , caracoles vivos, langosta viva, cangrejo vivo, almejas? , mejillones? , ostras? , pez de colores, tortuga, iguana, "
    "uvas pasas? , cebolla entera? , aguacate entero? , huevo de avestruz, castañas con piel, chiles secos, pimienta de cayena, "
    "esponja de cocina húmeda? , trapo con aceite? , ropa con lentejuelas=lentejuelas, ropa con botones de metal, vaqueros (remaches)=vaqueros, "
    "cinturón, hebilla, gorro con lentejuelas, disfraz, gorro de cumpleaños? , globo, globo de helio, papel de regalo metalizado, purpurina, confeti metálico"
},
"bebida_caliente": {
 1: "café, té, chocolate=chocolate caliente=chocolate a la taza, leche=leche caliente, Cola Cao=ColaCao, infusión=infusiones, manzanilla, poleo=poleo menta, "
    "Nesquik, café con leche, cortado, capuchino=cappuccino, caldo, tila",
 2: "carajillo, café solo=solo=expreso=espresso, café americano=americano, latte=café latte=caffè latte, macchiato=café manchado, mocha=moca=mocaccino, "
    "leche con cacao=leche con Cola Cao, colacao con leche? , té verde, té rojo=pu-erh, té negro, té chai=chai=chai latte, té matcha=matcha=matcha latte, rooibos=té rooibos, "
    "menta poleo, hierbaluisa=hierba luisa, valeriana, tomillo, romero? , jengibre=infusión de jengibre, té de jengibre, limón con miel=agua con limón, "
    "vino caliente=glühwein=vin chaud=vino especiado, ponche, sopa, consomé, caldo de pollo, caldo de cocido, sopa de miso, ramen? , "
    "leche con miel, golden milk=leche dorada=leche de cúrcuma, horchata caliente? , atole, champurrado, "
    "Irish coffee=café irlandés, queimada, rebujito? , grog, hot toddy=toddy, sake caliente=sake, mate=yerba mate=chimarrão, "
    "café bombón=bombón, café con hielo? , cola de mono? , café descafeinado=descafeinado, Nescafé, café de olla, "
    "chocolate con churros, submarino, Cacaolat caliente? , Milo, Ovomaltina=Ovomaltine, Puleva? , Pascual? , Nestlé? , "
    "té con leche=té inglés, earl grey, té de frutas=té de frutos rojos, infusión de frutas, té moruno=té marroquí=té con hierbabuena=té a la menta, hierbabuena, "
    "anís estrellado? , regaliz=palo de regaliz=infusión de regaliz, canela=infusión de canela, café de cebada=malta=cebada, achicoria",
 3: "flat white, cortado condensado=leche y leche=café bonbón, café asiático, café de Cartagena=asiático, carajillo de Baileys=Baileys caliente, carajillo quemado=cremat, "
    "café turco, café griego, café vietnamita, café cubano=cafecito, cortadito, café de puchero, café con canela, café con licor, trifásico, belmonte, "
    "lágrima=leche manchada=leche con unas gotas de café, café helado? , affogato? , ristretto, lungo, doppio=doble, cortado largo, americano largo, "
    "babyccino=leche con espuma, chocolate blanco caliente=chocolate blanco, chocolate a la española=chocolate espeso, chocolate suizo, chocolate con nata, "
    "té oolong=oolong, té blanco, té de jazmín=jazmín, sencha, genmaicha, hojicha, darjeeling, assam, english breakfast, lapsang souchong, "
    "kombucha? , té de Ceilán, té de burbujas? , bubble tea? , té de kombu? , "
    "manzanilla con anís, manzanilla con miel, tila con valeriana, melisa, lavanda, hibisco=flor de Jamaica=agua de Jamaica, cola de caballo, "
    "boldo, diente de león, ortiga, salvia, eucalipto, hinojo, anís verde, cardamomo, cúrcuma, hierba de San Juan, té de roca, "
    "Horlicks, Bournvita, Ricoré, Eko, Nescafé Dolce Gusto, Starbucks, Tassimo, Nespresso, Marcilla, Saimaza, Bonka, Hornimans, Pompadour, Lipton, Twinings, "
    "caldo de verduras, caldo de pescado, sopa de ajo, sopa castellana, crema de verduras, crema de calabaza, puré? , gazpacho? , "
    "glögg, mulled wine, cider caliente=sidra caliente, ponche de huevo=eggnog, rompope, ponche navideño, chocolate de Navidad, "
    "Sake (atsukan)=atsukan, makgeolli caliente? , tejate, pinolillo, agua de panela=aguapanela, canelazo, hervido, "
    "leche de almendras caliente, leche de avena caliente=leche de avena, bebida de avena caliente, leche de soja caliente, cacao puro=cacao, chocolate a la taza Valor=Valor, Chocolate Matías López? ",
 4: "café Vienés=vienés=Einspänner, Wiener Melange=melange, café cortado con leche condensada, café de Mallorca? , café caleta, carajillo de orujo, carajillo de coñac, carajillo de ron, "
    "barraquito, zaperoco? , café del tiempo? , cappuccino viennese, marocchino, bicerin, caffè corretto=corretto, red eye, black eye, dirty chai, cortado de soja, "
    "cold brew? , café de filtro=filtro=café de goteo, V60=pour over, Chemex, AeroPress, café de prensa francesa=prensa francesa, café de cafetera italiana=moka, sifón japonés, "
    "café de especialidad, café etíope, café de Colombia, café de Kenia, café Jamaica Blue Mountain=Blue Mountain, kopi luwak, café de Puerto Rico, "
    "yuanyang, teh tarik, masala chai, Thai tea=té tailandés, té de mantequilla=té tibetano=po cha, té de Mongolia=suutei tsai, sahlep=salep, "
    "kava? , yerba mate cocido=mate cocido, tereré? , guayusa, chicha caliente? , api morado, colada morada, "
    "té de ayahuasca? , té de coca=mate de coca, té de amapola? , té de hongos? , "
    "Ovaltine, Cacao Valor=Valor, Chocolate Nestlé Postres? , ColaCao Turbo, Nesquik Plus, Puleva Max? , "
    "consomé al jerez, caldo de huesos=bone broth, caldo gallego, sopa de pescado, bullabesa, sopa de cebolla, caldo de pollo de la abuela, "
    "sopa de fideos, pho, sopa wonton? , caldo dashi=dashi, miso, sopa de tomate? , "
    "agua caliente=agua tibia, agua con limón caliente, agua con jengibre y limón, vinagre de manzana con agua caliente? , leche con galletas? , "
    "zumo de naranja caliente? , zumo de manzana caliente=apple cider, sidra caliente asturiana? , calimocho caliente? , ponche Caballero=Ponche Caballero",
 5: "café de olla mexicano, café de pota, café de calcetín=café colado, guayoyo, tinto (Colombia)=tinto, cafecito cubano, cortadito con leche evaporada, "
    "café con huevo=egg coffee=café vietnamita con huevo, yuenyeung, kopi tubruk, ca phe sua da? , ca phe trung, qahwa=café árabe, café beduino, gahwa, "
    "té pu-erh añejo, té lapsang, té gyokuro, té kukicha, té bancha, té mugicha? , té de cebada tostada=boricha, té de maíz=oksusu cha, té de crisantemo, té de osmanthus, "
    "té de mantequilla de yak, té salado, chaas? , kahwa=té de Cachemira, noon chai=té rosa, té de rosas, té de azahar=azahar, té de lima=tila de lima? , "
    "infusión de rooibos rojo, honeybush, infusión de moringa, infusión de stevia, infusión de guanábana, té de muña, té de huacatay, té de tumbo, "
    "sbiten, medovukha caliente? , krupnik caliente, Feuerzangenbowle, Jagertee, Kinderpunsch, Bombardino, vov caliente? , "
    "caudle, posset, wassail, hot buttered rum=ron caliente con mantequilla, tom and jerry, flip, hot Cocoa? , "
    "atole de elote, atole de arroz, champurrado de Oaxaca, chocolate de agua, tejate, pozol? , chilate, cacao de Chiapas, "
    "canelazo ecuatoriano, hervido de naranjilla, agua de panela con queso, chocolate santafereño, api, mazamorra? , "
    "saloop, bavarois (bebida)? , chocolate de Bayona, chocolate de Astorga, chocolate de Villajoyosa, chocolate Sirvent? , Chocolatería San Ginés=San Ginés"
},
"princesa_disney": {
 1: "Cenicienta, Blancanieves, Ariel=la Sirenita, Bella, Aurora=la Bella Durmiente, Jasmín=Jasmine, Mulán, Pocahontas, Rapunzel, Elsa, Anna, Moana=Vaiana, Tiana, Mérida",
 2: "Raya, Elena de Ávalor=Elena, Sofía=Princesa Sofía=Sofía la Primera, Giselle=Encantada, Vanellope=Vanellope von Schweetz, Kida=Atlantis, Esmeralda, Megara=Meg, "
    "Jane=Jane Porter, Wendy, Campanilla, Nala, Asha=Wish, Mirabel=Encanto, Isabela Madrigal=Isabela, Leia=princesa Leia, Eilonwy, Melody, "
    "Fiona=princesa Fiona, Anastasia, Odette=la princesa cisne, Daisy=princesa Daisy? , Peach=princesa Peach? , Zelda? ",
 3: "Kiara, Vitani? , Maid Marian=Lady Marian=lady Marion, Kairi? , Alice=Alicia, Nani, Lilo, Mavis? , Calhoun? , Giselle de Encantada, Morgan=Morgan de Encantada, "
    "Ella=Cenicienta de 2015, Anastasia Tremaine, Drizella, la reina Elinor=Elinor, Iduna, Uma? , Mal=Descendientes, Evie, Audrey, Ben? , Jasmine de Aladdín 2019, "
    "Ariel de 2023, Halle Bailey? , princesa Amber=Amber, Vivian=Princesa Vivian, Hildegard? , Clio? , Jun, Hannah? , Sina? , Leilani, "
    "princesa Atta=Atta, Dot=princesa Dot, Hiro? , Honey Lemon? , Kim Possible? , Star Butterfly=Star vs. las fuerzas del mal=Star, princesa Bubblegum=Dulce Princesa? , "
    "Sapphira? , Ruby Gillman? , Calypso? , Mira? , Lucía? , Úrsula? , Maléfica, Kristoff? ",
 4: "Isabel de Elena de Ávalor=Isabel, princesa Naomi? , Carlota=Charlotte La Bouff=Lottie, Charlotte, Ariel (Ariel's Beginning)? , Ondina? , Attina, Alana, Adella, Aquata, Arista, Andrina, "
    "Lily (Sofía la Princesa)? , Cleo (Sofía)? , Hildegard (Sofía), Jun (Sofía), Lucinda? , Rapunzel de la serie=Enredados otra vez, Cassandra=Cass, "
    "Kidagakash=Kida Nedakh, Princess Aurora de Maléfica=Elle Fanning, Esmeralda de El jorobado, Elsa de Frozen II, Anna de Frozen II, Agnarr? , "
    "Sunshine? , Vanellope de Ralph rompe internet, princesas de Ralph rompe internet, Snow White de Rachel Zegler=Blancanieves de 2025, "
    "princesa Leia (Disney+)? , Padmé=reina Amidala=Amidala, Rey? , Ahsoka? , Kakamora? , Eilonwy de Taran y el caldero mágico=Taran y el caldero mágico, "
    "Nala de El rey león 2019, Kiara de El rey león 2, Zira? , Miranda? , Rosetta? , Fauna? , Silvermist? , Iridessa? , Vidia? , Periwinkle=Pervinca, "
    "Princesa Elsa de Arendelle=Arendelle, Mérida de DunBroch=DunBroch, Mulan de 2020=Mulán 2020, Hua Mulan=Fa Mulan, Ping=Ping (Mulán)",
 5: "Minnie=princesa Minnie? , Daisy Duck? , Melody (La Sirenita 2), Morgana? , Vanessa? , Marina del Rey? , Ariel's sisters=hermanas de Ariel, "
    "princesa Ivy? , Aurora de Kingdom Hearts? , Xion? , Namine? , Olette? , princesas de corazón=Princess of Heart, "
    "Princess Calla=Calla (Gnomeo)? , Juliet (Gnomeo y Julieta)=Julieta, princesa de los Ewoks? , Kneesaa=princesa Kneesaa, "
    "Elinor de Brave=reina Elinor, Moana de acción real? , Raya de Kumandra=Kumandra, Namaari, Virana, Sisu=Sisudatu? , "
    "princesa Malina? , Mira (Mira, guardiana real)=Mira, Ruby (Ruby Gillman)? , Nimona? , Arlo? , Mavis (Hotel Transilvania)? , "
    "Kida de Atlantis 2, Kaitlin? , Pocahontas II=Pocahontas 2, Matoaka, Rebecca Rolfe? , Jasmine (El retorno de Jafar), Princesa Jasmine de Agrabah=Agrabah, "
    "Belle de 2017=Emma Watson? , Cinderella de 1950, Blancanieves de 1937, Aurora de 1959, Ariel de 1989, Bella de 1991, Jasmín de 1992, "
    "Sofía de Encantadia? , Elena Castillo Flores, Valentina? , Naomi Turner, Mateo? , Chloe? , princesa Esmeralda de Ávalor? "
},
"bancos": {
 1: "Santander=Banco Santander, BBVA, CaixaBank=La Caixa=Caixa, Sabadell=Banco Sabadell, ING=ING Direct, Bankinter, Unicaja, Ibercaja, Kutxabank=Kutxa, Abanca, "
    "Bankia, Banco Popular=Popular, Openbank, Revolut, N26",
 2: "Cajamar, Caja Rural=Rural, Laboral Kutxa=Caja Laboral, Liberbank, Banco Mediolanum=Mediolanum, EVO Banco=EVO, Deutsche Bank, Triodos=Triodos Bank, "
    "Cetelem, Wizink, ImaginBank=imagin, Banco de España, Banco Central Europeo=BCE, Banco Mundial, Fondo Monetario Internacional=FMI, Banco Pichincha=Pichincha, "
    "BNP Paribas, HSBC, Barclays, Citibank=Citi, JPMorgan=JP Morgan=JPMorgan Chase=Chase, Bank of America, Goldman Sachs, Morgan Stanley, Wells Fargo, "
    "Crédit Agricole, Société Générale, UBS, Credit Suisse, Lloyds, NatWest, Banco de Santander? , Banco Sabadell Atlántico? , Caja Madrid, Caja Mediterráneo=CAM, "
    "Banco Pastor, Banesto, Argentaria, Banco Central Hispano=BCH, Banco Hispano Americano, Banco Bilbao, Banco Vizcaya, Banco Exterior, Caixa Galicia, Caixanova, "
    "Caja España, Caja Duero, CajaSur, Cajastur, BBK, Caja Navarra=CAN, Caja Castilla-La Mancha=CCM, Caixa Catalunya, Bancaja, "
    "Banco Caminos, Arquia=Arquia Banca, Banca March, Andbank, Renta 4, MyInvestor, Trade Republic, Bnext, Vivid=Vivid Money, Wise=TransferWise, PayPal? , "
    "Banco Inversis, Banco Cooperativo, Self Bank, Banco Sabadell (TSB)=TSB, Banco Pueyo, Caixa Ontinyent=Caixa Ontinyent, Colonya=Caixa Pollença, "
    "banco de alimentos=Banco de Alimentos, banco de sangre, banco de semen=banco de esperma, banco de peces, banco de arena, Cecabank, banco del parque=banco de madera=banco para sentarse",
 3: "Banco Nación=Banco de la Nación Argentina, Banco Galicia, Banco Macro, Banco Provincia, Bancolombia, Banco de Bogotá, Davivienda, BCP=Banco de Crédito del Perú, "
    "Interbank, Banco de Chile, BancoEstado, Banorte, Banamex=Citibanamex, Banco Azteca, Bradesco, Itaú, Banco do Brasil, Caixa Econômica Federal, Nubank, "
    "Banco Popular Dominicano, Banreservas, BHD, Banco Industrial, BAC, Banco General, Banco Pichincha, Banco Guayaquil, Banesco, Banco de Venezuela, Mercantil, "
    "Commerzbank, Sparkasse, Deutsche Bundesbank=Bundesbank, Raiffeisen, Erste Bank, UniCredit, Intesa Sanpaolo=Intesa, Monte dei Paschi=Monte dei Paschi di Siena, "
    "ABN AMRO, Rabobank, KBC, Belfius, Nordea, Danske Bank, Santander UK, Standard Chartered, RBS=Royal Bank of Scotland, Halifax, Monzo, Starling, "
    "Millennium BCP=Millennium, Caixa Geral de Depósitos=Caixa Geral, Novo Banco, Banco BPI=BPI, "
    "Mitsubishi UFJ=MUFG, Mizuho, Sumitomo, ICBC, Bank of China, China Construction Bank, Agricultural Bank of China, HDFC, ICICI, State Bank of India, "
    "Royal Bank of Canada=RBC, TD Bank=TD, Scotiabank, BMO, Commonwealth Bank, ANZ, Westpac, NAB, Capital One, US Bank, PNC, Charles Schwab, "
    "Banco Europeo de Inversiones=BEI, Banco Interamericano de Desarrollo=BID, Banco de Pagos Internacionales=BIS, Reserva Federal=Fed, Banco de Inglaterra, Banco de Japón, "
    "Banco Popular Español, Caja de Ahorros=caja de ahorros, Caja Rural de Navarra, Caja Rural del Sur, Globalcaja, Eurocaja Rural, Caja Rural de Granada, Caja Rural de Asturias, "
    "Caixa Rural Galega, Ruralvía? , Caja de Ingenieros, Caixa Guissona? , Banco Santander Río, Santander Consumer, Abanca Seguros? , "
    "Caja Inmaculada=CAI, Caja Granada, CajaMurcia, Caja Cantabria, Caja de Burgos, Caja Segovia, Caja Ávila, Caixa Penedès, Caixa Sabadell, Caixa Terrassa, Caixa Manresa, "
    "Monte de Piedad=Montepío? , Banco Gallego, Banco Etcheverría, Banco Guipuzcoano, Banco Urquijo, Banco Herrero, Banco Atlántico, Banco Zaragozano, Banco Simeón, "
    "Rumasa? , Banca Catalana, Banco de Valencia, Banco CAM, NovaGalicia Banco=NCG, Catalunya Banc, BMN=Banco Mare Nostrum, Unnim, CatalunyaCaixa, España Duero=Ceiss",
 4: "Bunq, Klarna, Lunar, Qonto, Shine, Holvi, Ualá, Mercado Pago, Brubank, Banco Inter, C6 Bank, Neon, PicPay, Chime, SoFi, Ally Bank, Discover? , "
    "Banco Mundial (BIRF)=BIRF, Asian Development Bank=Banco Asiático de Desarrollo, Banco Africano de Desarrollo, Nuevo Banco de Desarrollo=Banco de los BRICS, AIIB, BERD, "
    "CAF=Banco de Desarrollo de América Latina, Banco Centroamericano de Integración Económica=BCIE, Banco del Sur, ICO=Instituto de Crédito Oficial, Banco Hipotecario, "
    "Banco de Crédito Local, Banco de Crédito Industrial, Caja Postal, Banco Exterior de España, Banco de San Carlos, Banco de San Fernando, Banco de Isabel II, Banco de Barcelona, "
    "Medici=Banca Medici, Fugger=los Fugger, Rothschild=N M Rothschild, Lehman Brothers=Lehman, Bear Stearns, Northern Rock, Silicon Valley Bank=SVB, Credit Lyonnais, "
    "Banco Ambrosiano, Banco Santo Spirito, Banca di Roma, Banco di Napoli, Banco di Sicilia, Cassa di Risparmio, Banca Popolare, Hypo Real Estate, WestLB, HypoVereinsbank, "
    "Banco Espírito Santo=BES, Banif, Banco Português de Investimento? , ING-Diba, Comdirect, DKB, Postbank, Volksbank, Deutsche Apotheker? , "
    "Pictet, Julius Baer, Lombard Odier, Vontobel, Banque Pictet? , Banca Privada d'Andorra=BPA, Credit Andorrà, MoraBanc, Andbank, "
    "Banco Popular de Puerto Rico, FirstBank, Oriental, Banco Santander Puerto Rico? , Banco de Crédito de Bolivia, BancoSol, Banco Unión, Banco Mercantil Santa Cruz, "
    "Banco Itaú Paraguay, Banco Continental, Banco Atlas, BROU=Banco República, Banco Hipotecario del Uruguay, Scotiabank Chile, Banco BICE, Banco Security, Banco Falabella, Banco Ripley, "
    "BBVA Bancomer=Bancomer, Santander México, Inbursa, Banregio, Banco del Bajío=BanBajío, Afirme, Banjército, Banco Wal-Mart? , Coppel=BanCoppel, "
    "Banco Agrícola, Banco Cuscatlán, Banco Promerica, Ficohsa, Banpro, Lafise, Banco Nacional de Costa Rica, BCR, Banco de Costa Rica, Banistmo, Caja de Ahorros (Panamá)",
 5: "Banco Santander Totta, Banco Sabadell Miami, Banco Sabadell Mexico, BBVA Garanti=Garanti, BBVA Argentina=Banco Francés, BBVA Perú=Continental, BBVA Colombia, "
    "Banca Pueyo, Banco Alcalá, Banco Finantia, Banco Caixa Geral, Banco Cetelem, Banco Santander Consumer Finance, Bankoa, Fiare=Fiare Banca Ética, Banca Ética, "
    "Caixa Popular, Caja Rural de Teruel, Caja Rural de Soria, Caja Rural de Zamora, Caja Rural de Albacete, Caja Rural de Almendralejo, Caja Rural de Extremadura, "
    "Caja Rural de Jaén, Caja Rural de Salamanca, Caja Rural de Burgos, Caja Rural de Aragón=Bantierra, Caja Rural de Canarias? , CajaSiete, Caja Rural Central, "
    "Caixa Rural de Torrent, Caixa Rural de l'Alcúdia, Caixaltea? , Caja Rural de Villamalea, Caja Rural de Utrera, Caja Rural de Baena, Caja Rural de Nueva Carteya, "
    "Caja Rural de Cañete, Caja Rural de Fuentepelayo, Caja Rural de Guissona, Caixa de Crèdit dels Enginyers, Caja de Arquitectos=Arquia, Caja Laboral Popular, "
    "Ipar Kutxa, Vital Kutxa=Caja Vital, Caja Insular de Canarias, CajaCanarias, La Caja de Canarias, Sa Nostra, Caixa Balears? , Caja de Baleares, Caixa Laietana, Caixa Tarragona, "
    "Caixa Girona, Caixa Manlleu, Caja Rioja, Caja de Guadalajara, Caja Badajoz, Caja Extremadura, Caja Círculo=Caja Círculo Católico, Caja de Jaén, CajaGranada, Caja San Fernando, "
    "El Monte=Monte de Piedad de Sevilla, Cajasol, Caja de Huelva, Unicaja Banco, Banco Grupo Cajatres, Caja3, Caja Inmaculada Aragón, Banco CEISS, Liberbank Asturias, "
    "Banco de Madrid, Banco de Castilla, Banco de Andalucía, Banco de Vitoria, Banco de Crédito Balear, Banco Mapfre, Banco Cooperativo Español, Banco Halifax Hispania? , "
    "Barclays España, Deutsche Bank España, Citibank España, BNP Paribas España, Banco Espirito Santo España, Banco Caixa Geral España, Credit Agricole España? "
},
"raza_perro": {
 1: "labrador=labrador retriever=labradores, golden retriever=golden=golden retrivier, pastor alemán=pastor aleman, chihuahua, caniche=poodle, bulldog=bulldog francés, "
    "yorkshire=yorkshire terrier=yorki, husky=husky siberiano, beagle, dálmata, carlino=pug, galgo=galgo español, bóxer=boxer, teckel=salchicha=perro salchicha=dachshund, border collie",
 2: "bulldog inglés, pastor belga=malinois=pastor belga malinois, rottweiler, dóberman=doberman, pitbull=pit bull=american pit bull terrier, gran danés, san bernardo, "
    "pomerania=pomerano=lulú de pomerania, shih tzu, maltés=bichón maltés, bichón frisé=bichón, schnauzer=schnauzer miniatura, cocker=cocker spaniel, cavalier king charles=cavalier, "
    "mastín=mastín español, podenco=podenco andaluz, podenco ibicenco, setter=setter irlandés, pointer, bulterrier=bull terrier, jack russell=jack russell terrier, "
    "shiba inu=shiba, akita=akita inu, samoyedo, chow chow, shar pei, pastor australiano=australiano, corgi=welsh corgi, west highland=westie, "
    "boyero de berna=boyero, terranova, mastín napolitano, dogo argentino, dogo de burdeos, cane corso, presa canario=dogo canario, staffordshire=american staffordshire=amstaff, "
    "galgo afgano=afgano, whippet, lebrel, bretón=epagneul bretón, pastor vasco=euskal artzain txakurra, pastor de los Pirineos, mastín del Pirineo, gos d'atura=gos d'atura català, "
    "alaskan malamute=malamute, bichón habanero=habanero, pequinés, lhasa apso, pinscher=pinscher miniatura=mini pinscher, ratonero=ratonero bodeguero andaluz, "
    "fox terrier, schnauzer gigante, perro de agua=perro de agua español, basset hound=basset, bloodhound=sabueso, braco=braco alemán=braco de Weimar=weimaraner, dogo, spaniel=springer spaniel=springer, carea=carea leonés=pastor leonés, mestizo=chucho=sin raza=callejero",
}
})

# «País Vasco» en sentido amplio: la cola son los 252 municipios de la Comunidad Autónoma (Wikidata, nombre en castellano y en euskera);
# lo de Navarra y el País Vasco francés entra a mano en el nivel 4, porque mucha gente lo cuenta como Euskal Herria.
MANO["ciudad_euskadi"] = {
 1: "San Sebastián=Donostia=Donostia-San Sebastián=Donosti, Bilbao=Bilbo, Vitoria=Gasteiz=Vitoria-Gasteiz",
 2: "Getxo=Guecho, Barakaldo=Baracaldo, Irún=Irun, Eibar, Zarautz=Zarauz, Durango, Hondarribia=Fuenterrabía, Gernika=Guernica=Gernika-Lumo, Portugalete, Santurtzi=Santurce, "
    "Bermeo, Mundaka, Zumaia=Zumaya, Getaria=Guetaria, Tolosa, Arrasate=Mondragón, Errenteria=Rentería, Pasaia=Pasajes, Sestao, Basauri, Lekeitio=Lequeitio, Ondarroa",
 3: "Leioa=Lejona, Laudio=Llodio, Amorebieta=Amorebieta-Etxano, Hernani, Lasarte=Lasarte-Oria, Beasain, Azpeitia, Azkoitia, Bergara=Vergara, Oñati=Oñate, Elgoibar, "
    "Plentzia=Plencia, Sopela=Sopelana, Mungia=Munguía, Galdakao=Galdácano, Erandio, Zumarraga, Legazpi, Andoain, Orio, Deba, Mutriku=Motrico, Elorrio, Balmaseda, "
    "Laguardia=Guardia, Agurain=Salvatierra, Amurrio, Urretxu=Villarreal de Urrechua, Bakio, Elantxobe, Ea, Ibarrangelu, Gorliz, Urduliz, Berango, Lezama, Zierbena, Muskiz, "
    "Abanto=Abanto-Zierbena, Ortuella, Trapagaran=Valle de Trápaga, Zalla, Güeñes, Sodupe? , Arrigorriaga, Etxebarri, Ermua, Mallabia, Elgeta, Eskoriatza, Aretxabaleta, "
    "Lasarte, Usurbil, Astigarraga, Oiartzun, Lezo, Hernani, Urnieta, Villabona, Ordizia, Lazkao, Ataun, Idiazabal, Segura, Zegama, Oñate, Antzuola, Soraluze=Placencia de las Armas, "
    "Zestoa=Cestona, Aia, Errezil, Bidania, Lekunberri? , Labastida=Bastida, Elciego=Eltziego, Oyón=Oion, Lapuebla de Labarca, Labraza, Salinas de Añana=Añana, Llanteno? ",
 4: "Pamplona=Iruña=Iruñea, Bayona=Baiona, Biarritz=Miarritze, San Juan de Luz=Donibane Lohizune, Hendaya=Hendaia, Estella=Lizarra, Tudela, Elizondo, Leitza, Lesaka, Bera, "
    "Altsasu=Alsasua, Sangüesa, Olite, Tafalla, Ziburu=Ciboure, Ezpeleta=Espelette, Saint-Jean-Pied-de-Port=Donibane Garazi, Mauleón=Maule, Bidart=Bidarte, Anglet=Angelu, Igeldo=Igueldo, Algorta, Las Arenas=Areeta, Neguri, Deusto, Zorroza=Zorrotza, Gros=Egia? , Pasai Donibane=Pasajes de San Juan, Pasai San Pedro=Pasajes de San Pedro, Lasarte-Oria",
}

MANO.update({
"tiene_pantalla": {
 1: "móvil=teléfono=smartphone=teléfono móvil=iPhone, tele=televisión=televisor, ordenador=ordenador portátil=portátil=PC, tablet=tableta=iPad, cine=sala de cine, "
    "microondas, reloj inteligente=smartwatch=Apple Watch=reloj=reloj digital, cajero=cajero automático, consola=Nintendo Switch=Switch, calculadora",
 2: "lavadora, horno, frigorífico=nevera=nevera inteligente, coche=salpicadero=GPS=navegador del coche, cámara=cámara de fotos, Game Boy=Nintendo DS=PSP=consola portátil, "
    "monitor, proyector? , libro electrónico=Kindle=ebook, despertador digital=despertador, radio del coche, termostato, aire acondicionado, "
    "máquina de tabaco, máquina expendedora, autobús=pantalla del bus, metro=pantalla del metro, aeropuerto=panel de salidas, estación de tren, "
    "marcador=marcador del estadio=videomarcador, valla publicitaria digital=pantalla de publicidad, Times Square, datáfono=TPV, caja registradora=caja del súper, "
    "báscula digital=báscula, tensiómetro, termómetro digital=termómetro, pulsera de actividad=Fitbit=Mi Band, mando de la Switch? , Tamagotchi, "
    "ecógrafo=ecografía, monitor del hospital=monitor cardíaco, cabina de avión=avión, cafetera=Thermomix, robot de cocina, impresora, fotocopiadora, "
    "telefonillo con cámara=videoportero, GoPro, dron=mando del dron, teléfono fijo inalámbrico=teléfono inalámbrico, walkie? ",
 3: "pantalla de cine IMAX=IMAX, pantalla de autocine=autocine, cine de verano, pantalla de concierto=concierto, festival, discoteca, estadio, "
    "pantalla táctil, kiosko de McDonald's=quiosco de McDonald's=pantalla de pedidos, máquina de autopago=autocobro, surtidor de gasolina=surtidor, parquímetro=parquímetro de la ORA, "
    "máquina de billetes=máquina de billetes de Renfe, validadora? , torno del metro? , taxímetro=taxi, bus turístico? , tren AVE=AVE=tren, avión (respaldo)=pantalla del asiento del avión, "
    "videojuego de recreativa=máquina recreativa=arcade=recreativa=recreativas, pinball, máquina tragaperras=tragaperras, bingo electrónico, máquina de karaoke=karaoke, "
    "frigorífico Samsung=Family Hub, horno inteligente, placa de inducción=vitrocerámica, lavavajillas, secadora, aspiradora robot? , Roomba? , "
    "caldera=caldera de gas, alarma=alarma de casa=panel de alarma, ascensor (pantalla de pisos)=ascensor, pantalla del ascensor, "
    "Nintendo 3DS=3DS, Wii U=mando de la Wii U, Steam Deck, PlayStation Portable, PS Vita, Atari Lynx, Tamagotchi, Furby Connect? , "
    "gafas de realidad virtual=Oculus=Meta Quest=Apple Vision Pro=gafas VR, Google Glass, casco de moto inteligente? , visor? , "
    "ecosonda=sonda de pesca, sónar, radar, osciloscopio, polímetro=multímetro, glucómetro, pulsioxímetro, TAC, resonancia=resonancia magnética, rayos X? , "
    "desfibrilador, bomba de insulina, Holter? , respirador, incubadora? , máquina de diálisis, robot Da Vinci, "
    "e-reader=Kobo, PDA=Palm, Pocket PC, BlackBerry, Nokia, busca=buscapersonas, mp3=reproductor mp3=iPod, iPod nano, discman? , "
    "cámara réflex, cámara de vídeo=videocámara=handycam, cámara de seguridad=monitor de vigilancia, monitor de bebé=vigilabebés, intercomunicador",
 4: "televisor de tubo=tele de tubo=CRT, plasma=tele de plasma, OLED, smart TV, Chromecast? , Apple TV? , Fire TV? , Echo Show=Alexa con pantalla=Alexa, Google Nest Hub, "
    "marco digital=marco de fotos digital, Polaroid? , Nintendo Game & Watch=Game & Watch, Virtual Boy, Sega Game Gear=Game Gear, Neo Geo Pocket, WonderSwan, "
    "Tamagotchi Pix, Digimon (vpet)=Digivice, Pokéwalker, Pokédex? , Nintendo DSi, PSP Go, Switch Lite, Switch OLED, Switch 2, Steam Deck OLED, ROG Ally, "
    "Kindle Paperwhite, Kindle Oasis, Remarkable, tableta gráfica con pantalla=Cintiq, Wacom, "
    "Garmin=GPS de mano=Garmin de bici, ciclocomputador, pulsómetro, reloj de buceo=ordenador de buceo, reloj Casio=Casio, calculadora gráfica=Texas Instruments=Casio fx, "
    "Atari? , Minitel, terminal bancario, teletexto? , telex? , fax con pantalla, centralita, contestador automático, "
    "máquina de café de oficina=máquina de café, nevera de Coca-Cola=vending, máquina de fotos=fotomatón, máquina de garra=máquina de peluches, "
    "kiosco de información=punto de información, mapa interactivo, tótem digital, escaparate digital, pantalla de Burger King=pantalla de pedidos de Burger King, "
    "coche Tesla=Tesla, CarPlay=Apple CarPlay, Android Auto, espejo retrovisor digital, head-up display=HUD, cámara de marcha atrás, tacógrafo, "
    "cuadro de mandos del avión=glass cockpit, simulador de vuelo, cabina del tren, sala de control, torre de control, "
    "pizarra digital=PDI=pizarra electrónica, mesa de mezclas digital, sintetizador, piano digital, caja de ritmos, pedal de guitarra digital=pedalera, "
    "máquina de coser computerizada, termómetro de cocina, báscula de cocina, freidora de aire=airfryer, panificadora, olla programable, Thermomix TM6=TM6",
 5: "pantalla de tinta electrónica=e-ink, LCD, LED, cristal líquido, pantalla de fósforo, nixie=tubo Nixie, VFD=display fluorescente, panel de siete segmentos=display de siete segmentos, "
    "cuadro de mandos del Delorean? , ordenador de a bordo, ECU? , panel del Halcón Milenario? , Pip-Boy, terminal de Fallout? , HAL 9000=HAL, KITT=el coche fantástico, "
    "la tele de Teletubbies=Teletubbies=Tinky Winky, Bender? , WALL-E=EVA=Eve, Baymax? , Robot de Interstellar=TARS, C-3PO? , "
    "pantalla del Nintendo Power Glove? , visor de cámara=visor electrónico, monitor de estudio, monitor de producción=monitor de referencia, teleprompter=autocue, "
    "chyron? , claqueta digital=claqueta electrónica, marcador de baloncesto=reloj de posesión=24 segundos, cronómetro de natación, tablero de ajedrez electrónico, "
    "reloj de ajedrez=reloj de ajedrez digital, máquina del millón, Simon? , Tamagotchi Uni, Bop It? , Furby? , Speak & Spell, "
    "audiómetro, retinógrafo, campímetro, autorrefractómetro, espirómetro, electrocardiógrafo, monitor de constantes, capnógrafo, bomba de infusión, "
    "colposcopio, endoscopio, gastroscopio, laparoscopio, ecocardiógrafo, mamógrafo, densitómetro, "
    "contador inteligente de la luz=contador de la luz, contador del gas? , cargador de coche eléctrico=punto de recarga, inversor solar, estación meteorológica, "
    "detector de metales, sonda de temperatura, analizador de gases, osciloscopio digital, analizador de espectro, "
    "máquina de tickets de turno=dispensador de turnos, pantalla de turnos=el número de la carnicería, panel del ambulatorio, panel de quirófano"
},
"licor": {
 1: "pacharán=patxaran, orujo, Licor 43=licor cuarenta y tres=43, Baileys, Jägermeister=Jäger=Jagger, limoncello=limoncelo=limonchelo, anís=anís del Mono, ron, whisky=güisqui, vodka, ginebra=gin, tequila, "
    "crema de orujo, licor de hierbas=orujo de hierbas, Ruavieja",
 2: "brandy=coñac=cognac, Cointreau, Grand Marnier, Malibú=Malibu, Amaretto=Disaronno, Sambuca, Frangelico, Kahlúa=Kahlua, Tía María, Ponche Caballero=ponche, "
    "licor de café, licor de manzana=manzana verde=Manzanita, licor de melocotón=Melocotón, licor de mora=moras, licor de avellana, licor de cereza=Cherry, "
    "Agua de Valencia? , Absenta=absenta=ajenjo, pastís=Pastis, Pernod, Ricard, ouzo, raki, grappa, aguardiente, chinchón=anís Chinchón, "
    "Calvados, mezcal, pisco, cachaça, sake, soju, Campari, Aperol, Martini=vermú=vermut, Cynar, Fernet=Fernet Branca, Ratafía, Hierbas de Mallorca=herbes, "
    "Licor Café, Tunel=Túnel de Mallorca, Kalua? , Licor de bellota, licor de madroño, aguardiente de Cazalla=Cazalla, anís de Rute, Marie Brizard, "
    "Southern Comfort, Drambuie, Chartreuse, Bénédictine=Benedictine, Galliano, Midori, Curaçao=Blue Curaçao=curasao, Triple Sec, Pacharán Zoco=Zoco, Basarana, "
    "Licor 43 Orochata? , crema catalana (licor)=licor de crema catalana, licor de turrón, Mistela, moscatel? , oporto? , jerez? , marsala? ",
 3: "Bitter Kas? , Pimm's, Chambord, Crème de cassis=cassis, Crème de menthe=pippermint=Pippermint, Peppermint Get=Get 27, Strega, Fireball, Goldschläger, Goldwasser, "
    "Becherovka, Unicum, Jagertee? , Ouzo 12, Mastika, Arak, Tsipouro, Rakia, Palinka=pálinka, Slivovitz, Kirsch, Poire Williams=licor de pera, Pacharán navarro, "
    "Aguardiente antioqueño, Guaro, Singani, Chicha? , Licor de guindas=guindilla? , Mistela de Valencia, Hierbas Ibicencas=hierbas ibicencas, Palo de Mallorca=Palo, "
    "Gin Larios=Larios, Beefeater, Tanqueray, Bombay Sapphire, Hendrick's, Gin Mare, Puerto de Indias, Absolut, Smirnoff, Grey Goose, Eristoff, "
    "Bacardí=Bacardi, Barceló, Brugal, Havana Club, Captain Morgan, Cacique, Arehucas, Ron Miel=ron miel canario, Bumbu, "
    "J&B, Ballantine's, Johnnie Walker, Jack Daniel's, Cutty Sark, DYC, Chivas, Jameson, Macallan, Glenfiddich, Jim Beam, Four Roses, "
    "Veterano, Soberano, 103=Osborne 103, Carlos I, Terry=Centenario Terry, Magno, Fundador, Torres 10, Lepanto, Cardenal Mendoza, "
    "Hennessy, Rémy Martin, Martell, Courvoisier, José Cuervo, Patrón, Don Julio, Olmeca, Sauza, Jose Cuervo Especial? , "
    "licor de hierbas gallego, licor de castañas, licor de miel=miel, licor de arándanos, licor de violetas, licor de rosas, licor de canela, licor de chocolate, "
    "licor de plátano=banana, licor de coco, licor de piña, licor de fresa, licor de frambuesa=framboise, licor de higo, licor de nueces=nocino, licor de anís estrellado, "
    "licor de endrinas, licor de sidra=aguardiente de sidra, aguardiente de orujo, orujo blanco, crema de whisky, crema de café, crema de arroz con leche, Licor 43 Baristo, "
    "Sabra, Advocaat=licor de huevo, Rompope, Mozart=licor de chocolate Mozart, Godiva, Amarula, Cachaça 51=51",
 4: "Ratafía catalana, Licor de Montserrat=Aromes de Montserrat, Frígola=licor de tomillo, Calisay, Licor de las Hierbas de Galicia, Licor Café de Galicia, Aguardiente de Galicia, "
    "Tostadillo? , Ojén=aguardiente de Ojén, Anís de La Asturiana, Anís del Duende? , Anís Castellana, Anís Machaquito, Anís El Clavel? , Anís Las Cadenas, "
    "Pacharán Etxeko, Pacharán La Navarra, Pacharán Atxa, Patxaran Basarana, Patxaran Zoco, Txapela? , Licor de manzana Kalanbre? , "
    "Ruavieja crema, Licor de hierbas Panizo? , Licor 43 Horchata, Licor 43 Chocolate, Cortés de Arana? , Gabriel Boudier, Bols, De Kuyper, Marie Brizard Anisette=anisette, "
    "Bénédictine DOM, Chartreuse verde, Chartreuse amarilla, Izarra, Génépi, Suze, Lillet, Dubonnet, Byrrh, Picon=Amer Picon, "
    "Averna, Montenegro, Ramazzotti, Lucano, Nonino, Braulio, Amaro=amaro, Branca Menta, Limoncino, Nocino, Mirto=licor de mirto, Strega Alberti, Maraschino=marrasquino, Luxardo, "
    "Tuaca, Licor Beirão=Beirão, Ginjinha=ginja, Aguardente, Medronho, Poncha, "
    "Akvavit=aquavit, Brennivín, Gammel Dansk, Underberg, Kümmel, Schnapps=schnaps, Rumple Minze, Killepitsch, Becherovka Lemond, "
    "Żubrówka, Krupnik, Wiśniówka, Nalewka, Horilka, Chacha, Tutovka, Arak libanés, Zivania, Ouzo Plomari, Tentura, Mastiha, "
    "Baijiu, Maotai, Shochu, Umeshu=licor de ciruela, Awamori, Makgeolli? , Arrack de Sri Lanka, Feni, Lambanog, Tuba? , "
    "Caña=caña de azúcar=aguardiente de caña, Charanda, Sotol, Raicilla, Bacanora, Pox, Xtabentún, Licor de Damiana=Damiana, Kalhua? , Ron Zacapa, Diplomático",
 5: "Aromes de Montserrat, Licor de Hierbas Fonda? , Hierbas Túnel, Palo Tunel, Hierbas Dulces, Herbes Seques, Calvo? , Licor Calisay, Licor Bombón? , "
    "Anís Tenis? , Chinchón Seco Especial, Anís de Cazalla Miura, Anís Machaquito Dulce, Anís Marie Brizard? , Anís El Mono Seco, Anís La Violetera? , "
    "Aguardiente de Barbastro? , Moscatel de Málaga? , Pajarete, Arrope? , Licor de Bellotas Extremeño, Licor de Cereza del Jerte=Licor de Cerezas del Jerte, Gloria Bendita? , "
    "Crema de Orujo Panizo, Orujo de Potes, Orujo de Liébana, Aguardiente de Hierbas de Galicia IGP, Ratafia de Ponts? , Ratafia Russet, Licor de Nueces Cuenca? , "
    "Resolí=resolí de Cuenca, Mistela de Cuenca? , Zurracapote? , Queimada=licor de queimada, Licor de Guindas de Alanís? , Licor de Membrillo, Licor de Granada, "
    "Licor de Algarroba, Licor de Bellota de Jabugo? , Licor de Hinojo, Licor de Poleo, Licor de Café Maragato? , Licor de Arroz con Leche Ruavieja? , "
    "Fernet-Vallet, Cynar 70, Bitter Truth? , Pimento Dram, Falernum, Allspice Dram, Crème de Violette, Crème de Noyaux, Crème de Banane, Parfait Amour, "
    "Mandarine Napoléon, Van der Hum, Kahlúa Especial? , Tia Maria Cold Brew? , Licor Beirão Velho? , Sloe gin=ginebra de endrinas, Damson gin, "
    "Hierbas de Ibiza Marí Mayans=Marí Mayans, Frígola Ibicenca, Palo Tunel Mallorquín, Licor de Algarrobas, Absenta Teichenné=Teichenné, Absenta 55 Mari Mayans"
},
"marvel_pelis": {
 1: "Iron Man, Los Vengadores=Vengadores=The Avengers=Avengers, Spider-Man=Spiderman=Spider-man, Thor, Capitán América=Capitán América: el primer vengador, Black Panther, "
    "Guardianes de la Galaxia, Doctor Strange, Deadpool, Vengadores: Endgame=Endgame=Avengers Endgame, Vengadores: Infinity War=Infinity War, Ant-Man, Hulk=El increíble Hulk, Lobezno=X-Men",
 2: "Iron Man 2, Iron Man 3, Thor: el mundo oscuro, Thor: Ragnarok=Ragnarok, Thor: Love and Thunder, Capitán América: el soldado de invierno=El soldado de invierno, "
    "Capitán América: Civil War=Civil War, Capitán América: Brave New World, Vengadores: la era de Ultrón=La era de Ultrón=Age of Ultron, Guardianes de la Galaxia Vol. 2=Guardianes de la Galaxia 2, "
    "Guardianes de la Galaxia Vol. 3=Guardianes de la Galaxia 3, Spider-Man: Homecoming=Homecoming, Spider-Man: Lejos de casa=Lejos de casa=Far From Home, Spider-Man: No Way Home=No Way Home, "
    "Ant-Man y la Avispa=Ant-Man 2, Ant-Man y la Avispa: Quantumanía=Quantumanía, Capitana Marvel=Captain Marvel, The Marvels, Black Widow=Viuda Negra, "
    "Shang-Chi y la leyenda de los Diez Anillos=Shang-Chi, Eternals=Los Eternos, Doctor Strange en el multiverso de la locura=Doctor Strange 2, Black Panther: Wakanda Forever=Wakanda Forever, "
    "Deadpool 2, Deadpool y Lobezno=Deadpool & Wolverine, Thunderbolts=Thunderbolts*, Los Cuatro Fantásticos=4 Fantásticos=Cuatro Fantásticos=Los 4 Fantásticos, Los 4 Fantásticos: primeros pasos, "
    "Spider-Man 2, Spider-Man 3, The Amazing Spider-Man, The Amazing Spider-Man 2, Spider-Man: un nuevo universo=Un nuevo universo=Into the Spider-Verse=Spider-Verse=Spiderverse, Spider-Man: cruzando el multiverso=Across the Spider-Verse, "
    "Venom, Venom: habrá matanza, Venom: el último baile, Morbius, Madame Web, Kraven el cazador=Kraven, X-Men 2, X-Men: la decisión final, X-Men: primera generación, "
    "X-Men: días del futuro pasado, X-Men: Apocalipsis, X-Men: Fénix Oscura=Fénix Oscura, X-Men orígenes: Lobezno, Lobezno inmortal, Logan, Los Nuevos Mutantes, "
    "Big Hero 6, Blade, Ghost Rider, Daredevil, Elektra, Punisher=The Punisher, Hulk (2003), El increíble Hulk (2008), Los 4 Fantásticos y Silver Surfer, Cuatro Fantásticos (2015), "
    "Vengadores: Doomsday=Avengers: Doomsday, Spider-Man: Brand New Day=Brand New Day, Blade II, Blade: Trinity",
 3: "Howard, un nuevo héroe=Howard el pato, Capitán América (1990), El Castigador (1989), Nick Furia (1998)? , Man-Thing, Ghost Rider: espíritu de venganza, "
    "Punisher: zona de guerra, Spider-Man: más allá del Spider-Verso? , Spider-Man: Beyond the Spider-Verse, Blade (2026)? , Los Cuatro Fantásticos (1994), "
    "Generation X, Doctor Strange (1978), El increíble Hulk (1977)? , X-Men (2000), X2, Deadpool (2016), Venom 3, Morbius (2022), Madame Web (2024), "
    "Spider-Man (1977)? , Spider-Man contraataca? , Hombre Araña? , Vengadores: Secret Wars=Avengers: Secret Wars=Secret Wars, Armor Wars? , Shang-Chi 2? , Blade? , "
    "Iron Man y Hulk: héroes unidos? , Hulk vs.? , Los Vengadores: el nacimiento? , Planeta Hulk? , El invencible Iron Man? , Thor: Tales of Asgard? , "
    "Ultimate Avengers? , Doctor Strange: hechicero supremo? , Next Avengers? , Iron Man: la rebelión del Technovore? , Avengers Confidential? , Marvel Rising? ",
},
"forma_muy": {
 1: "mazo, súper=super, muy, mogollón, un montón, cantidad, que flipas, mucho, demasiado, re=requete, ultra, hiper=híper, extremadamente, tope=a tope, pila=una pila",
 2: "un huevo, de la hostia=de puta madre? , tela=tela marinera, la hostia, un puñado, la leche, la de Dios, la tira, a saco, a lo bestia, bestial, brutal, "
    "más que nada, sumamente, extraordinariamente, tremendamente, enormemente, terriblemente, increíblemente, totalmente, completamente, absolutamente, realmente, "
    "bastante, harto, cien por cien=al cien por cien, un rato=un rato largo, un taco? , un cojón, la mar de, la mar, que te cagas=que te cagas lorito, "
    "a full=full, mil=mil veces, que no veas, cosa mala, cosa fina, a mansalva, a porrillo, a granel, a punta pala, a cascoporro, a manta, la pera, "
    "muchísimo, requeteguay? , superguay=súper guay, megaguay? , mega, archi, sobre manera=sobremanera, en extremo, al máximo, hasta arriba, hasta las cejas, "
    "de narices, de muerte, de cine, de miedo, de lujo, de locos, de escándalo, de película, de infarto, de campeonato, de traca",
 3: "requetebién=requete, requetebonito? , rebién=re bien, rebueno? , archiconocido=archi, supermegahiper? , extra, ultra, top, top total, lo más, más que, como la copa de un pino, "
    "un montonazo, un pastizal, una barbaridad, una burrada, una pasada, una animalada, una salvajada, una brutalidad, una exageración, un disparate, un despropósito, "
    "la caña, a cholón=a cholón? , hasta el moño? , a tutiplén, a punta de pala, a cántaros, a raudales, a espuertas, a carretadas, a patadas, a montones, por un tubo, "
    "a lo grande, a lo loco, por todo lo alto, la repanocha, el no va más, la releche, la rehostia, la polla=la hostia en verso? , de pm=de puta madre, "
    "una cosa bárbara=bárbaro, tremendo, cosa seria, un mundo, lo más grande, la caraba, la monda, la bomba, la repera, la leche en verso? , "
    "fenomenal, fenomenalmente, sobradamente, excesivamente, desmesuradamente, exageradamente, notablemente, considerablemente, profundamente, altamente, inmensamente, "
    "sumamente, sobremanera, en grado sumo, en demasía, de sobra, con creces, sin medida, a más no poder, a rabiar, a reventar, a tope de power=tope de power",
 4: "bien=bien bonito, bien de=bien de gente, harto=harto bueno, re contra=recontra, recontra, refeo? , retebién=rete, rete, bien re, bastantísimo, demasié, una mijilla? , "
    "un güevo=un huevo, un webo, cantidubi? , cantidad de, mazo de, pila de, mogollón de, la tira de, un fuerral? , muchismo? , muuuy=muuy, mucho mucho, "
    "a cascoporro, a punta pala, a manta, a tutiplén, a granel, a puñados, a capazos, a carretillas, a chorros, a mares, a porradas, a saco paco, "
    "que te cagas, que te mueres, que lo flipas, que alucinas, que te caes, que te meas, que no es normal, que no veas, que te mueres de risa, que es la leche, "
    "nivel Dios, en plan muy, en plan, rollo muy? , de la muerte, de la leche, de la hostia, de la ostia, de la pera, de la ostia puta? , de cojones, "
    "brutalmente, salvajemente, bestialmente, ridículamente, absurdamente, obscenamente, escandalosamente, asquerosamente (de bueno), asquerosamente, horriblemente, terriblemente, "
    "sobradísimo, demasiao=demasiado, bastante bastante, mucho más, superior, súper súper, ultra mega, hiper mega, mega mega, sumo, máximo, "
    "muchote? , un mazo, un cacho, un pegote? , una pasada de, la mar de bien, la mar de bonito, la mar de bueno, guay del Paraguay? , total, totalísimo",
 5: "cosa mala de, la de san Quintín? , a troche y moche, a pote, a mogollón, a gogó, a la ene potencia, a lo ruso? , a destajo, por arrobas, por quintales, "
    "lo que no está escrito, como un piano, como una catedral, como una casa, como la copa de un pino, como un templo, como un camión, como Dios, que pa qué, "
    "pa qué te cuento, que tela, pa' flipar, pa mear y no echar gota, pa'l arrastre? , un fracatán, un chorro, chingo, un chingo, bien chido? , harto (Chile), "
    "re-mil=remil, requetecontra, recontramil, archirequete, re piola? , una banda, un montón de, bocha, un toco, un pedazo, una ponchada, una ponchada de, "
    "un huevo y la yema del otro, un riñón, un ojo de la cara? , una pila de, un porrón, un porrón de, un pegote de, un cerro, un cerro de, una montaña, "
    "eminentemente, harto, sobremodo, sobremanera, asaz, harto (literario), muy mucho, bien bien, bien de, de lo más, de lo lindo, de lo lindo bonito? , "
    "a tope de, a todo trapo, a toda leche, a toda hostia, a toda castaña, a toda pastilla, a todo gas, a todo meter, a toda mecha, a toda velocidad"
},
"calzado": {
 1: "zapatillas=zapatillas de deporte=deportivas=bambas=tenis=playeras, botas, sandalias, chanclas, tacones=zapatos de tacón, zapatos, mocasines, botines, alpargatas, "
    "zapatillas de casa=pantuflas=zapatillas de estar por casa, katiuskas=botas de agua=botas de lluvia, náuticos, manoletinas=bailarinas",
 2: "chancletas, Crocs=crocs, Converse, Vans, botas de montaña=botas de trekking, botas militares=botas de combate, Dr. Martens=Martens, botas de cowboy=botas camperas=botas tejanas, "
    "botas de esquí, botas de fútbol=botas de tacos=tacos, zapatillas de ballet=puntas=zapatillas de punta, zapatos de claqué=claqué, zapatos de flamenco, "
    "cuñas=zapatos de cuña, plataformas=zapatos de plataforma, stilettos=tacón de aguja, salones=zapatos de salón, peep toes=peep toe, slingbacks, mules=zuecos, zuecos, "
    "zapatos de cordones=oxford=Oxford, blucher, brogues, castellanos, botas de agua, botas de nieve=apreskí=après-ski, UGG=botas UGG=botas australianas, "
    "esparteñas, menorquinas=avarcas, chancla de dedo=havaianas, Birkenstock, sandalias romanas=romanas, sandalias de tiras, sandalias de plataforma, sandalias de tacón, "
    "botas altas=botas mosqueteras, botas por la rodilla, botines Chelsea=Chelsea, mocasines de borlas, slippers, slip on, merceditas, francesitas? , "
    "zapatillas de running=zapatillas de correr, zapatillas de baloncesto, zapatillas de pádel, zapatillas de tenis, escarpines=escarpines de agua=zapatillas de agua, "
    "patines? , aletas? , pies de gato=gato, botas de equitación=botas de montar, botas de motorista=botas de moto, botas de seguridad=botas de trabajo, zuecos de enfermera=zuecos de hospital",
 3: "sabot? , espadrilles, kitten heel=tacón kitten, tacón ancho, tacón cuadrado, block heel, Mary Jane=Mary Janes, D'Orsay, chinelas, babuchas, alpargatas de esparto, "
    "albarcas, abarcas, madreñas=zuecos de madera, zuecos holandeses, chapines, geta, zori, tabi, huaraches, mocasines indios, mukluks, valenki, "
    "botas de goma, botas de pescador=vadeadores, botas de vaquero, botines peep toe, botas calcetín, botas de agua de Hunter=Hunter, botas Timberland=Timberland, "
    "zapatillas de skate=zapatillas de skater, zapatillas de baloncesto altas=botas de baloncesto, zapatillas minimalistas, zapatillas barefoot=barefoot, five fingers=Vibram FiveFingers, "
    "zapatillas de trail, zapatillas de ciclismo=calas, zapatillas de spinning, zapatillas de golf=zapatos de golf, zapatillas de baile=zapatos de baile, zapatos de salsa, "
    "zapatos de novia, zapatos de comunión, botas de flamenca? , zapatos de charol=charol, zapatos de ante=ante, sandalias de cangrejo=cangrejeras, cangrejeras, "
    "zapatillas de lona, deportivas blancas, sneakers, chunky sneakers=zapatillas chunky, Air Force 1? , Stan Smith? , Jordan? , Yeezy? , New Balance? , "
    "botas de goretex=Gore-Tex? , botas de alta montaña=botas de escalada? , crampones? , raquetas de nieve, botas de patinaje=patines de hielo, botas de snowboard, "
    "botas de agua de niño=katiuskas de niño, zapatillas con luces=zapatillas de luces, zapatillas con ruedas=Heelys, patucos, peúcos=peucos, zapatitos de bebé",
 4: "bota de caña alta, botín de tacón, bota de cuña, sandalia de cuña, sandalia joya, sandalia griega, sandalia gladiadora=gladiadoras, sandalias de pescador, sandalias franciscanas, "
    "zapatillas de esparto, alpargatas valencianas, alpargatas de cintas, abarcas menorquinas, avarques, zapatillas de esgrima, zapatillas de lucha, zapatillas de boxeo, "
    "botas de rugby, botas de béisbol, zapatillas de atletismo=clavos=zapatillas de clavos, botas de alpinismo, botas de cazador=botas de caza, botas de agua de pesca, "
    "chanclas de piscina=chanclas de goma, chanclas de ducha, chanclas de playa, sliders=chanclas de pala, zapatillas de hotel, zapatillas de andar por casa con pompón, "
    "pantuflas de animales, pantuflas de unicornio? , zapatillas de abuelo, zapatillas de cuadros, botas de pirata, botas de mosquetero, zapatos de arlequín? , "
    "chopines, pattens, poulaines, zapatos de punta, zapatos de bufón, zapatos de payaso, zapatos de tacón de hombre, zapatos de Cenicienta=zapato de cristal, zapatillas de rubí=zapatos rojos de Dorothy, "
    "Manolos=Manolo Blahnik, Louboutin=suela roja, Jimmy Choo, Prada? , Gucci? , Balenciaga? , Camper, Mascaró, Pikolinos, Panama Jack, Callaghan, Mustang? , Paredes? , "
    "Geox, Clarks, Ecco, Skechers, Merrell, Salomon, Hoka, On Running? , Asics? , Mizuno? , Brooks? , Saucony? , Kelme? , Joma? , John Smith? , Munich? , Victoria, "
    "zapatos ortopédicos, plantillas? , calzado de seguridad, zapatos de chef, zuecos de cocina, botas de bombero, botas de soldado, botas de paracaidista",
 5: "bota de caña media, bota pescadora, bota montañera, bota de agua forrada, bota de piel vuelta, borceguíes=borceguí, coturnos, cáligas, galochas, zoclos, almadreñas, "
    "chanclos, zapatos de carey? , zuecos de Galicia=zocas, zocas, alpargatas de esparto riojanas, alpargatas de Caravaca? , espardeñas, abarcas de goma, abarcas de Mallorca, "
    "ojotas, cotizas, guaraches, tsukkakesandal? , jika-tabi, waraji, setta, okobo, pokkuri, lotus shoes=zapatos de loto, klompen, pampooties, opanci, "
    "bast shoes=lapti, lapti, brogan, cothurnus? , crakows, hessian boots=botas húsar, botas Wellington=wellingtons, botas jodhpur=jodhpur, botas desert=desert boots, botas chukka=chukka, "
    "botas Blundstone=Blundstone, botas Red Wing=Red Wing, botas de goma Aigle=Aigle, botas de agua Igor, chanclas Ipanema, chanclas Rider, sandalias Teva=Teva, sandalias Keen=Keen, Chaco, "
    "zapatillas Onitsuka Tiger? , Kawasaki? , J'hayber, Paredes, Bestard, Chiruca, Tempe, Lottusse, Magnanni, Carmina, Yanko, Martinelli, Gioseppo, Wonders, Hispanitas, "
    "zapatos de baile latino, zapatos de tango, zapatos de swing, zapatillas de jazz, zapatillas de gimnasia rítmica=punteras, medias puntas, zapatillas de danza contemporánea? , "
    "zapatillas de futsal=zapatillas de fútbol sala, zapatillas de balonmano, zapatillas de voleibol, zapatillas de squash, zapatillas de bádminton, zapatillas de bolos"
},
"ropa_espanola": {
 1: "Zara, Mango, Pull&Bear=Pull and Bear=Pull, Bershka, Stradivarius, Massimo Dutti, Desigual, Springfield, Cortefiel, Oysho, Lefties, Women'secret=Women secret",
 2: "Bimba y Lola, El Ganso, Loewe, Balenciaga, Purificación García, Adolfo Domínguez, Custo Barcelona=Custo, Pedro del Hierro, Uterqüe, Zara Home? , Primark? , "
    "Hoss Intropia, Sfera, Tendam, Scalpers, Silbon, Pompeii, Hawkers, Ecoalf, Sita Murt, Roberto Verino, Agatha Ruiz de la Prada, Jesús del Pozo, Ágata Ruiz? , "
    "Paco Rabanne=Rabanne, Carolina Herrera, Manolo Blahnik, Pronovias, Rosa Clará, Victorio & Lucchino, Ana Locking, Teresa Helbig, Duyos, Juanjo Oliva, "
    "Loreak Mendian, Ternua, Kelme, Joma, Munich, Victoria, Camper, Pikolinos, Mascaró, Panama Jack, Callaghan, Mustang, Paredes, "
    "Mayoral, Tuc Tuc, Neck & Neck=Neck and Neck, Tizzas? , Bóboli, Gocco, Brownie, Lola Casademunt, Naf Naf? , Amichi, Alma en Pena, Laagam, Sézane? , "
    "Dolores Promesas, Mirto, Façonnable? , Polo Club? , Gant? , Lacoste? , Ralph Lauren? , Tommy Hilfiger? , Levi's? ",
 3: "Uniqlo? , Brownie Spain=Brownie, Blue Banana, Nude Project, Ouftivu? , Pompeii Brand, Wildside? , Wuitusu? , Bershka Men? , Sinéad Gorey? , "
    "TwoJeys, Cos? , Pinko? , Ba&sh? , Maje? , Sandro? , Bimba? , Hoss, Intropia, Lola Li, Castañer, Pretty Ballerinas, Unisa, Magrit, Lodi, Jaime Mascaró, "
    "Mango Man, Massimo Dutti Men? , Kiabi? , Merkal, Tino González, Martinelli, Gioseppo, Wonders, Hispanitas, Fluchos, Pablosky, Garvalín, Biomecanics, "
    "El Corte Inglés=Corte Inglés, Emidio Tucci, Easy Wear, Southern Cotton, Dustin, Green Coast, Fórmula Joven, Iriarte? , Mirto Madrid=Mirto, Félix Ramiro? , Ermenegildo? , Cortefiel Man? , Mr. Wonderful? , Sorbito? , Coosy, Anekke, Misako, Parfois? , Bimani? , "
    "Lupo, Loewe Perfumes? , Puig? , Pacha? , Kling, La Martina? , Cuplé, Bdba? , Sita Murt Barcelona, Pedro García, Carmina Shoemaker, Andrés Sardá, "
    "Cristóbal Balenciaga, Mariano Fortuny=Fortuny, Pertegaz=Manuel Pertegaz, Elio Berhanyer, Jesús del Pozo, Francis Montesinos, Sybilla, Antonio Miró, "
    "Palomo Spain, Moisés Nieto, Juan Vidal, María Escoté, Ana Locking, Leandro Cano, Eñaut? , Lorenzo Caprile, Hannibal Laguna, Ion Fiz, Teresa Helbig, Alvarno, "
    "Dos Odiseas? , Thinking Mu, Skfk=Skunkfunk, Ecoalf, Basic Minds? , Pompeii, Natural World? , Satorisan, Koröshi, Chiruca, Tempe? , Inditex",
}
})

MANO["ciudad_andalucia"] = {
 1: "Sevilla, Málaga, Granada, Córdoba, Cádiz, Almería, Huelva, Jaén, Marbella",
 2: "Jerez=Jerez de la Frontera, Algeciras, Ronda, Úbeda, Baeza, Antequera, Motril, Nerja, Torremolinos, Benalmádena, Fuengirola, Estepona, El Puerto de Santa María=El Puerto=Puerto de Santa María, "
    "Sanlúcar=Sanlúcar de Barrameda, Chiclana=Chiclana de la Frontera, San Fernando, Tarifa, Dos Hermanas, Écija, Carmona, Osuna, Linares, Lucena, El Ejido, Roquetas=Roquetas de Mar, Mojácar, "
    "Vejer=Vejer de la Frontera, Conil=Conil de la Frontera, Rota, Chipiona, La Línea=La Línea de la Concepción, Mijas, Frigiliana, Arcos=Arcos de la Frontera, Priego de Córdoba, Almuñécar",
 3: "Zahara de los Atunes=Zahara, Matalascañas, El Rocío, Sotogrande, Puerto Banús, San José (Níjar)=San José de Níjar, Bolonia, Caños de Meca=Los Caños de Meca, Agua Amarga, Las Negras, "
    "Isla Cristina, Ayamonte, Punta Umbría, Lepe, Moguer, Palos de la Frontera, Aracena, Jabugo, Cazorla, Alcalá la Real, Andújar, Bailén, Martos, Guadix, Loja, Lanjarón, Pampaneira, Capileira, "
    "Trevélez, Salobreña, Baza, Huéscar, Montilla, Cabra, Baena, Puente Genil, Palma del Río, Pozoblanco, Alcalá de Guadaíra, Utrera, Morón de la Frontera, Lebrija, Mairena del Aljarafe, Tomares, "
    "Coria del Río, Estepa, Marchena, Grazalema, Setenil=Setenil de las Bodegas, Zahara de la Sierra, Olvera, Medina-Sidonia=Medina Sidonia, Barbate, Puerto Real, Torrox, Vélez-Málaga=Vélez Málaga, "
    "Rincón de la Victoria, Alhaurín de la Torre, Coín, Manilva, Casares, Benahavís, Archidona, Vera, Níjar, Adra, Huércal-Overa, Garrucha, Carboneras, Cabo de Gata? , Tabernas, Vícar",
}

MANO.update({
"tiene_espejo": {
 1: "baño=cuarto de baño, coche=retrovisor=espejo retrovisor, armario, ascensor, peluquería=peluquero, tocador, polvera=espejo de mano, probador=probadores, gimnasio, "
    "dentista=espejo del dentista, moto=retrovisor de la moto, habitación=dormitorio, recibidor=entrada",
 2: "cámara réflex=réflex, telescopio, periscopio, microscopio, faro, caleidoscopio, discoteca=bola de discoteca=bola de espejos, bola de discoteca, "
    "estudio de baile=academia de baile=clase de ballet, sala de ballet, camión, autobús, bicicleta=retrovisor de bici, casco de moto? , "
    "parasol del coche=espejo del parasol, neceser, bolso, estuche de maquillaje=paleta de maquillaje, maquillaje=polvos compactos, "
    "Blancanieves=la madrastra de Blancanieves=espejito espejito, Alicia a través del espejo=Alicia, casa del terror=casa de los espejos=laberinto de espejos, feria, "
    "hotel=habitación de hotel, restaurante (baño)? , bar, lavabo, mueble de baño, espejo de pie=vestidor, vestidor, cómoda, "
    "jaula de pájaro=periquito=jaula, pecera? , juguete de bebé=gimnasio de bebé, cuna? , ascensor de El Corte Inglés? , escaparate=tienda, centro comercial, "
    "cruce=espejo de tráfico=espejo convexo de calle, garaje=parking, aparcamiento, gasolinera? , supermercado (espejo de seguridad)=supermercado, cajero? , "
    "Versalles=Salón de los Espejos=Galería de los Espejos, panel solar? , láser, linterna=foco, faro del coche, lámpara",
 3: "horno solar=cocina solar, central solar=heliostato=termosolar, telescopio James Webb=James Webb, telescopio Hubble=Hubble, telescopio reflector, satélite, sextante, "
    "endoscopio? , otoscopio, oftalmoscopio, laringoscopio, espejo dental, lámpara de quirófano, "
    "proyector? , fotocopiadora, escáner, impresora láser, lector de CD=reproductor de CD, Blu-ray, cámara de fotos antigua, cámara sin espejo? , "
    "ventana espía=cristal espía=espejo de una cara=sala de interrogatorios, comisaría=sala de interrogatorios, casino, ascensor de hotel, "
    "taxi, tren=baño del tren, avión=baño del avión, barco=camarote, autocaravana, caravana, tráiler, "
    "Harry Potter=espejo de Oesed=Oesed=espejo de Erised=Erised, el espejo de Oesed=Oesed, La bella y la bestia=espejo mágico de la Bestia, Shrek=espejo mágico de Shrek, Black Mirror, "
    "Narciso? , Medusa (Perseo)=escudo de Perseo, Perseo, vampiro (no tiene reflejo)? , Bloody Mary=Verónica, Candyman, Drácula? , "
    "palacio de los espejos, Palacio de Cristal? , Alhambra? , mezquita? , Sala de los Espejos del Palacio Real, Palacio Real, teatro=camerino, camerino, "
    "Ikea=espejo de Ikea? , tocador de abuela, coqueta, aparador, perchero con espejo, puerta del armario, puerta corredera, mampara? , "
    "espejo de aumento, espejo con luz, espejo de cuerpo entero, espejo de pared, espejo de cortesía, espejo de feria, espejo deformante",
 4: "teatro de títeres? , cámara oscura, linterna mágica, zoótropo? , praxinoscopio, estereoscopio, heliógrafo, telégrafo óptico, faro de Alejandría, "
    "rayos de Arquímedes=espejos de Arquímedes, observatorio, radiotelescopio? , telescopio de Newton, Gran Telescopio Canarias=GTC, Calar Alto, ELT, "
    "colector solar, concentrador solar, horno solar de Odeillo=Odeillo, Gemasolar, PS10, central de Sanlúcar? , "
    "cajas de luz, espejo infinito=efecto infinito=túnel infinito, Infinity Room=Yayoi Kusama=sala infinita, museo de ilusiones=Museo de las Ilusiones, "
    "espejo de la verdad, espejo del alma? , espejo mágico, espejo encantado, espejo del Rey Arturo? , Galadriel=espejo de Galadriel, El señor de los anillos? , "
    "Doctor Strange=dimensión espejo=Mirror Dimension, Mirror Master=Maestro de los Espejos, Mirror Mirror? , Through the Looking-Glass? , "
    "espejo de obsidiana=espejo de John Dee, espejo veneciano, espejo de Murano, espejo isabelino, espejo de cornucopia=cornucopia, espejo de vestidor, espejo de bolsillo, "
    "consola=consola con espejo, cabecero con espejo, techo con espejos=motel, motel, sex shop? , club de striptease? , sala de espera? , "
    "ascensor de cristal, cabina de fotos=fotomatón, maquinilla de afeitar? , afeitado=espejo de afeitar, barbería, salón de belleza, spa, centro de estética, "
    "probador de zapatos=zapatería, óptica=óptico, joyería, perfumería, tienda de ropa, Zara, Primark? , sastrería, tienda de novias",
 5: "espejo de Claude? , espejo de John Dee, espejo de los Arnolfini=El matrimonio Arnolfini=Los Arnolfini, Las Meninas=Velázquez, La Venus del espejo=Venus del espejo, "
    "Un bar aux Folies-Bergère=Un bar del Folies-Bergère, Narciso de Caravaggio=Narciso, Magritte=La reproducción prohibida, Escher=Mano con esfera reflectante, "
    "Anish Kapoor=Cloud Gate=la Judía de Chicago=The Bean, Kapoor, espejo de Galadriel, espejo de Oesed, espejo de Erised, espejo de la Reina Malvada, espejo del Sombrerero? , "
    "Lady of Shalott=La dama de Shalott, Oculus (película), Espejos (película)=Mirrors, Candyman (película), Us=Nosotros (película)? , El cisne negro=Cisne negro, "
    "Jordan Peele? , reflejo de Dorian Gray? , Dorian Gray? , Gollum? , Pennywise? , "
    "lente de Fresnel? , retrorreflector=catadióptrico=ojos de gato, catadióptrico, chaleco reflectante? , señal de tráfico (reflectante)? , ojo de gato, "
    "espejo de Lloyd, interferómetro=LIGO, espejo semitransparente=beam splitter, prisma? , espejo dicroico, espejo de Bragg, láser de rubí? , "
    "pantalla de reflectancia, cubo de esquina, retrorreflector lunar=la Luna (retrorreflectores del Apolo), Apolo 11, espejo de un microscopio antiguo, cámara Polaroid? , "
    "kaleidoscopio infantil, tamagotchi? , juguete de periquito, pájaro (espejo de jaula), cazo de cobre? , bandeja de plata? , cuchara (reflejo)? , agua=lago (reflejo)? "
},
"se_congela": {
 1: "agua, hielo=cubitos=cubitos de hielo, helado=helados, comida=sobras=tupper, carne, pescado, pan, guisantes, verduras=verdura congelada, pizza=pizza congelada, "
    "lago=lagos, río, mar? , pantalla=ordenador=el ordenador se congela=móvil=el móvil, imagen=la imagen, polo=polos, el tiempo, manos=pies=dedos",
 2: "croquetas, San Jacobos=san jacobo, nuggets, patatas fritas=patatas congeladas, gambas=langostinos=marisco, calamares=anillas de calamar, merluza, sardinas, "
    "fresas=fruta=frutas del bosque, plátano congelado=plátano, uvas congeladas=uvas, mango, zumo, leche materna=leche, caldo, sopa, cocido, lentejas, salsa=tomate frito? , "
    "masa=masa de pizza, hojaldre, empanadillas, gyozas, pan de molde, bollos? , tarta=tarta helada, tarta al whisky, mantequilla, queso rallado, nata? , "
    "carne picada, pollo, hamburguesas, salchichas, chuletas, filetes, pavo, cordero? , rape, bacalao, atún? , pulpo, mejillones, "
    "óvulos=congelar óvulos, embriones, esperma=semen, células madre, cordón umbilical, sangre? , vacunas, "
    "cuenta bancaria=cuenta=cuentas, sueldo=salario=los sueldos, precio=precios, alquiler=alquileres, pensiones, plazas=oposiciones? , contratación, "
    "carretera=hielo en la carretera, nieve, lluvia=lluvia helada, granizo? , charco=charcos, fuente, cascada, catarata, cristal del coche=parabrisas, tuberías=tubería, "
    "la sangre=se me congela la sangre, sonrisa, cara, el cuerpo, la nariz, las orejas, el corazón? , el cerebro=brain freeze=dolor de cabeza por helado, "
    "Elsa=Frozen, Olaf? , mamut=mamuts, Walt Disney (leyenda)=Walt Disney, Ötzi? , Han Solo=carbonita, Capitán América, Mr. Freeze",
 3: "Polo Norte=Ártico, Antártida, glaciar, iceberg, permafrost, tundra, Siberia, Groenlandia, Alaska, Islandia? , "
    "nitrógeno líquido, CO₂=dióxido de carbono=hielo seco, alcohol? , vodka? , gasolina? , aceite de oliva=aceite, vino, cerveza=cerveza en el congelador, botella de cava, refresco=lata de refresco, "
    "cubitera, granizado=granizada, sorbete, smoothie, frappé? , slush=granizado de Fanta, polo flash=flash=flashes, Calippo, Frigopie, Drácula, Mikolápiz, "
    "pantalla del móvil=el móvil se congela, Windows=pantallazo, juego=videojuego, partida, vídeo=Netflix, YouTube, llamada=videollamada, Zoom, internet? , "
    "imagen congelada=fotograma, plano congelado=freeze frame, el balón (la pelota en el aire)? , fichajes=mercado de fichajes, salario mínimo, deuda, tipos de interés, "
    "ayudas, subvenciones, presupuestos, plantilla=contrataciones, obras? , conversaciones=negociaciones, relación? , amistad? , "
    "Han Solo en carbonita=carbonita, Fry de Futurama=Futurama=Philip J. Fry, Austin Powers, Encino Man=el hombre de Encino? , Capitán América en el hielo, Ötzi=el hombre de hielo, "
    "Walt Disney criogenizado=criogenización=criónica, criónica, Jack de Titanic=Jack Dawson=Titanic, Jack Torrance=El resplandor, Mr. Freeze=Señor Frío, Iceman? , Frozone=Frozono, "
    "Sub-Zero, Elsa de Frozen=Elsa, Anna (Frozen), Arendelle, Narnia=la Bruja Blanca, Invierno nuclear? , Jon Nieve? , Rey de la Noche? , Caminantes Blancos",
 4: "trucha congelada, rodaballo, lenguado, gallo, dorada, lubina, salmón, emperador, pez espada, sepia, chipirones, navajas, almejas, berberechos, cigalas, carabineros, bogavante, centollo, "
    "pimientos asados, espinacas congeladas=espinacas, brócoli, coliflor, judías verdes, alcachofas, setas, maíz, menestra, pisto, sofrito, salteado, "
    "arroz=arroz congelado, paella, lasaña, canelones, pasta fresca, ravioli, tortellini, noquis=ñoquis, tortilla=tortilla de patatas congelada, pimientos rellenos, "
    "aguacate, limón=zumo de limón, jengibre, ajo picado, hierbas=perejil, cebolla picada, pimiento, tomate, puré de calabaza, puré de patata=puré, "
    "galletas=masa de galletas, magdalenas, bizcocho, croissants=cruasanes, napolitanas, churros, porras, buñuelos, rosquillas, gofres, tortitas, crepes, "
    "cubitos de café, cubitos de leche materna, cubitos de caldo, cubitos de vino, cubitos con flores, cubitos con fruta, "
    "esperma de toro, embrión de vaca, semillas=banco de semillas=bóveda de Svalbard, Svalbard, ADN, muestras biológicas, tejidos, plasma, "
    "salario de los funcionarios=sueldo de los funcionarios, pensiones de jubilación? , bonos=activos, bienes=embargo, cuentas de un club=cuentas del Barça, "
    "precio de la luz, precio del gas, precio de la gasolina, alquiler de vivienda, cuotas, matrícula universitaria, tasas, impuestos, "
    "lago helado=patinaje sobre hielo, pista de hielo, fiordo, bahía, puerto (en invierno), San Petersburgo=Neva, canales de Ámsterdam, Moscú, Laponia, Canadá, Yakutsk",
 5: "lago Baikal=Baikal, lago Superior, mar Báltico, mar de Ojotsk, mar de Barents, estrecho de Bering, paso del Noroeste, Volga, Yeniséi, Lena, San Lorenzo, Danubio (en invierno)? , "
    "Ganímedes? , Europa (luna), Encélado, Plutón, Tritón, cometa=cometas, Marte (casquetes)=casquetes polares, polo sur de Marte, "
    "hidrógeno=hidrógeno sólido, helio? , mercurio (sólido)=mercurio, metano, amoníaco, nitrógeno sólido, oxígeno líquido? , argón, "
    "anticongelante? , salmuera? , agua salada, agua del grifo, agua con azúcar, leche condensada? , sirope=almíbar, miel? , mermelada? , "
    "cuerpo humano=criopreservación, Ted Williams=cabeza de Ted Williams, James Bedford, Alcor, Instituto de Criónica, embrión congelado, óvulos vitrificados=vitrificación, "
    "reloj? , reloj de arena? , momento=un instante, fotografía, cuadro? , escena=la escena, pausa=pausar? , el aliento=vaho? , las lágrimas, el sudor, "
    "rana de bosque=Lithobates sylvaticus, tortuga pintada? , pez de hielo, tardígrado=osos de agua, gusano de hielo, oso polar? , pingüino? , "
    "Elsa congelando a Anna=corazón congelado, la Reina de las Nieves, Jack Frost, Jadis, Iceman de X-Men=Hombre de Hielo, Killer Frost, Frost Giants=gigantes de hielo, Ymir, Jotunheim"
},
"flor": {
 1: "rosa=rosas, margarita=margaritas, tulipán=tulipanes, girasol=girasoles, orquídea=orquídeas, clavel=claveles, lirio=lirios, amapola=amapolas, jazmín, lavanda, "
    "violeta=violetas, azucena, flor de loto=loto, hortensia=hortensias, geranio=geranios",
 2: "crisantemo, gardenia, petunia, dalia, camelia, magnolia, azahar=flor de azahar, buganvilla=buganvilla, gladiolo, narciso, jacinto, peonía, begonia, "
    "lila, rododendro, azalea, hibisco, flor de cerezo=sakura=cerezo, flor del almendro=almendro, nenúfar, flor de pascua=poinsettia, alhelí, pensamiento=pensamientos, "
    "nomeolvides, diente de león, campanilla=campanillas, iris, lirio de los valles=muguet, edelweiss=flor de las nieves, cactus (flor)? , jara, retama, brezo, "
    "siempreviva, malva, caléndula, manzanilla, verbena, salvia, romero (flor)? , tomillo (flor)? , azafrán (flor)=azafrán, flor de calabacín, alcachofa (flor)? , "
    "amaranto, anémona, fresia, gerbera, lisianthus, ranúnculo, astromelia, estrelitzia=ave del paraíso, anturio, cala=calas, alcatraz, protea, nardo, "
    "flor de lis, mimosa, glicinia, madreselva, adelfa, dama de noche, galán de noche, pasionaria=flor de la pasión, celinda, rosa de Jericó? , rosa del desierto",
 3: "aster, cosmos, zinnia, alegría=alegría de la casa=impatiens, clivia, amarilis, cyclamen=ciclamen, prímula, primavera (flor)=prímulas, gazania, portulaca, verdolaga, "
    "aguileña, dedalera, digital, espuela de caballero=delphinium, altramuz=lupino, boca de dragón=dragón=antirrhinum, conejitos, clavelina, minutisa, "
    "lantana, plumbago, jazmín estrellado, jazmín de Madagascar, galán de día, dama de noche, flor de la canela, jacarandá, tabachín=framboyán, flamboyán, tulipán africano, "
    "frangipani=plumeria, tiaré, flor de maracuyá, flor de mayo, flor de muerto=cempasúchil, cempasúchil, tagete, clavel chino, clavel del aire, bromelia, "
    "orquídea mariposa=phalaenopsis, vanda, cattleya, dendrobium, cymbidium, zapatito de Venus, orquídea abeja, flor del cadáver=Rafflesia, Rafflesia, titán arum=flor cadáver, "
    "loto azul, loto sagrado, victoria amazónica=Victoria regia, nenúfar gigante, jacinto de agua, lirio de agua, "
    "malvarrosa=malva real, malvavisco, digitalis, belladona, beleño, estramonio, adormidera=amapola del opio, eléboro, acónito, "
    "rosa china, rosa de té, rosa damascena=rosa de Damasco, rosa canina=escaramujo, rosa trepadora, rosal, mini rosas? , rosa azul? , rosa negra? , "
    "flor de naranjo, flor de limonero, flor de manzano, flor de melocotonero, flor de olivo, flor de vid? , flor de saúco=saúco, flor de tilo=tila? , "
    "tulipán negro, tulipán holandés, narciso de los poetas, junquillo, campanilla de invierno=galanthus, eranthis, crocus=azafrán de primavera, muscari, allium, fritillaria",
 4: "astrantia, scabiosa, eryngium=cardo azul, cardo, cardo mariano, equinácea, rudbeckia, helenio, coreopsis, gaillardia, achillea=milenrama, milenrama, "
    "nigella, cornflower=aciano, aciano, neguilla, lino (flor), borraja, consuelda, viborera, ajenjo? , santolina, siempreviva amarilla, helicriso, "
    "sedum? , aeonium? , echeveria? , kalanchoe, flor de cera=hoya, estefanotis, mandevilla=dipladenia, bougainvillea? , abutilón, fucsia, "
    "tulipán loro, peonía arbustiva, rosa de Alejandría, rosa gallica, rosa Banksiae, rosa mosqueta, rosa de Siria, rosa de Sharon, "
    "lotus berthelotii=pico de paloma, tajinaste, violeta del Teide, cardón? , drago? , flor del Teide=tajinaste rojo, "
    "orquídea fantasma, orquídea vampiro? , orquídea mono=Dracula simia, orquídea paloma=flor del Espíritu Santo, orquídea tigre, orquídea negra, vainilla=flor de vainilla, "
    "kadupul, flor de jade, puya raimondii, flor de Juliet=rosa Juliet, rosa Kadupul? , chocolate cosmos=cosmos de chocolate, lirio cobra, lirio araña, "
    "loto de las Indias, flor del desierto=rosa del desierto, wollemia? , welwitschia, flor de cactus saguaro, pitahaya (flor)=reina de la noche, reina de la noche, "
    "clavel del poeta, clavellina, dianthus, gipsófila=paniculata, statice=limonium, delfinio, consuelda real, veronica, lavatera, aquilegia",
 5: "Aconitum napellus, Gentiana lutea=genciana, genciana, árnica, edelweiss alpino? , rododendro alpino, saxífraga, androsace, soldanella, ranúnculo glacial, "
    "Narcissus pseudonarcissus, Tulipa sylvestris, Ophrys apifera, Ophrys speculum, Orchis italica, Serapias, Cephalanthera, Epipactis, Limodorum, "
    "pamplina, colleja, hierba de San Roberto, geranio de los Pirineos, lirio de los Pirineos, ramonda, borderea? , Ramonda myconi, "
    "Lithops (flor)? , Stapelia=estrella de mar=flor estrella, Hoya kerrii, Strongylodon=enredadera de jade, Passiflora caerulea, Clerodendrum, Brugmansia=floripondio, floripondio, "
    "trompeta de ángel, Datura, Ipomoea=campanilla morada=dondiego, dondiego de noche=Mirabilis, Gloria de la mañana=ipomea, Thunbergia, Bignonia, Campsis=trompeta trepadora, "
    "Mussaenda, Ixora, Heliconia=pico de loro=langosta? , Etlingera=bastón del emperador, Alpinia=jengibre rojo, Costus, Calathea (flor)? , Spathiphyllum=espatifilo, "
    "Sarracenia? , Nepenthes? , atrapamoscas=dionea? , drosera? , Corpse lily? , Amorphophallus titanum=titán arum, Hydnora africana, Juanulloa? , "
    "flor de lino azul, flor de achicoria, flor de rúcula? , flor de cebollino, flor de borraja, flor de capuchina=capuchina, capuchina, pensamiento silvestre, "
    "Middlemist red=camelia Middlemist, rosa Juliet, orquídea Shenzhen Nongke, orquídea de oro de Kinabalu, Gibraltar campion, Franklinia, Encephalartos woodii? "
},
"programa_infantil": {
 1: "Barrio Sésamo=Sesame Street, Los Lunnis=Lunnis, Club Megatrix=Megatrix, Art Attack, Pocoyó, Peppa Pig, Doraemon, Bob Esponja, Los Fruittis, Pippi Calzaslargas, "
    "Teletubbies, Dora la exploradora=Dora, Club Disney, Barney, David el gnomo",
 2: "La bola de cristal, Los Mundos de Yupi=Yupi, Los payasos de la tele=Gaby Fofó y Miliki=Gaby Fofó Miliki y Milikito, Un globo dos globos tres globos=Un globo, Leticia Sabater? , "
    "Cantinflas show? , La Banda=La banda de Disney Channel? , Zona Disney, Disney Club, Clan TVE=Clan, Bit a bit? , El Club de Clan, Los Algos, "
    "Pokémon, Digimon, Oliver y Benji, Dragon Ball, Shin Chan, Caillou, Pingu, Bob el constructor=Bob el Constructor, Thomas y sus amigos, Bananas en pijama, "
    "La Patrulla Canina=Patrulla Canina=Paw Patrol, Bluey, Masha y el oso, Super Wings, PJ Masks=Héroes en pijama, Pepa Pig? , Lazy Town, Los Backyardigans, "
    "Las tres mellizas, Willy Fog=La vuelta al mundo de Willy Fog, D'Artacán y los tres mosqueperros=D'Artacán, Érase una vez, Erase una vez el hombre, La abeja Maya, Heidi, Marco, "
    "Los Pitufos, Los Snorkels, Los Fraguel=Fraggle Rock, Los Teleñecos=Muppets=Los Muppets, Bola de Dragón=Bola de Drac, Los Simpson? , Hora de aventuras, Phineas y Ferb, "
    "Los Picapiedra, Scooby-Doo, Tom y Jerry, Looney Tunes, Mickey Mouse Clubhouse=La casa de Mickey Mouse, Jake y los piratas de Nunca Jamás, Doctora Juguetes, Sofía la Primera, "
    "Peppa, George, Ben y Holly, Bing, Hey Duggee, Cleo y Cuquín, Cantajuego=CantaJuego, Los Lunnis y Lucrecia, Lucrecia? , Pocoyo",
 3: "Sabadabada, El Kiosko? , El Club Super 3=Club Super 3, Super 3, Xai Xai? , Babalà, Leticia? , Nubeluz, Cosquillas, El Chavo del Ocho=El Chavo, Los Chiripitifláuticos, "
    "Los Chiripitiflauticos, Antena 3 Kids? , Telebasura? , A tope? , Megatrix, Cyberclub, Telecinco Club Megatrix? , Desayuna con Alegría? , Alegría? , "
    "Barrio Sésamo (Espinete)=Espinete, Don Pimpón, Coco, Epi y Blas=Epi=Blas, Triqui=el Monstruo de las Galletas, Gustavo, Caponata, Chema el panadero=Chema, "
    "Los Lunnis (Lubina)=Lubina, Lucho? , Lulila? , Lupita? , Los Mundos de Yupi (Astrako)=Astrako, Txupi? , Cubitus, Bobobo, Kiteretsu, Ranma, Doctor Slump=Arale, "
    "Campeones=Oliver y Benji, Mazinger Z, Comando G, Los caballeros del Zodiaco, Sailor Moon, Card Captor Sakura=Sakura, Hamtaro, Beyblade, Yu-Gi-Oh!=Yu-Gi-Oh, Bakugan, "
    "Inazuma Eleven, Naruto? , One Piece? , Detective Conan=Conan, Kochikame, Kiteretsu, Pretty Cure? , Los Caballeros del Zodíaco, "
    "Las Supernenas, El laboratorio de Dexter, Johnny Bravo, Coraje el perro cobarde, Ed, Edd y Eddy, Rugrats, Hey Arnold, Jimmy Neutrón, Danny Phantom, Las aventuras de Jimmy Neutron, "
    "Los padrinos mágicos, Kim Possible, Lilo y Stitch: la serie, Recess=La banda del patio, Doug, Pepper Ann, Los Thornberrys, Rocket Power, Zatchbell? , "
    "Barrio Sésamo (Abelardo)=Abelardo, Los Payasos de la Tele (Milikito)=Milikito, Rita Irasema? , Fofito, Emilio Aragón (Milikito)? , "
    "Sopa de Gansos? , Hola Raffaella? , Bricomanía? , Waku Waku, El Gran Juego de la Oca? , Juego de niños, Grand Prix=Grand Prix del verano, ¿Quién da más? ",
 4: "Dabadabada, La cometa blanca, Planeta imaginario, El Planeta Imaginario, Sesame Street (Barrio Sésamo 1979)? , Los Chiripitifláuticos, Locomotoro, Capitán Tan, Valentina, "
    "La casa del reloj, Los Electroduendes=La bola de cristal (Electroduendes), Hola Chicos, Cajón desastre, El Kiosko de TVE, La Banda del Patio, Nomeolvides? , "
    "Los Morancos? , Tutti Frutti? , Club Mickey Mouse, El club de Mickey Mouse, Telecupón? , Brigada Mamarracha? , "
    "Leticia Sabater en Telecinco? , Hello Kitty, Rainbow? , Postman Pat=Pat el cartero, Fireman Sam=Sam el bombero, Noddy, Teo, Los Hermanos Koala, Tweenies, "
    "Tinga Tinga, Pocoyo (Elly)=Elly, Pato (Pocoyó)=Pato, Loula=Loula, Pajaroto? , Valle de Ojerosos? , "
    "Las Tortugas Ninja=Tortugas Ninja, He-Man=He-Man y los Masters del Universo, She-Ra, Transformers, Los Cazafantasmas? , Los Osos Amorosos, Rainbow Brite? , "
    "Las aventuras de los Snorkels, Los Diminutos, Los Trotamúsicos, La familia Telerín=Los Telerines, Vamos a la cama=los Telerines, Pumuky, Banner y Flappy? , "
    "Barbapapá, Musculator? , Sandokán, Ulises 31, Jayce, Mofli el último koala, Los Osos Gummi, Patoaventuras, TaleSpin=Aventuras en la casa de los osos? , Chip y Chop, "
    "La Pantera Rosa, Super Ratón, El Pájaro Loco, Los Pequeños Picapiedra? , Hanna-Barbera? , Los Autos Locos, Pierre Nodoyuna? , Hong Kong Phooey? , "
    "Isidoro, Garfield y sus amigos=Garfield, Snoopy, Charlie Brown, Bugs Bunny, Correcaminos, Piolín, Silvestre, Pepe Le Pew, Speedy González, Lucas, Porky",
 5: "Un globo, dos globos, tres globos (Torrebruno)=Torrebruno, Antoñito Garrido? , Fernando García Tola? , Mayra Gómez Kemp? , Kiko Ledgard? , Miliki? , Fofó? , Gaby? , "
    "Los Chiripitifláuticos (Locomotoro)=el Capitán Tan, Valentina, Los Chiripitifláuticos Hipo? , Tío Aquiles=Mazinger? , Los Lunnis (Lucrecia), Lunnis (Lulo)=Lulo, Lupita la Lunni? , "
    "Barrio Sésamo (Ernie y Epi)? , Espinete y Don Pimpón, Chema y Ruth? , Matilde, Perico y Periquín? , Los Payasos de Torrebruno? , Ánimo, Mamá? , "
    "El Monstruo de las Galletas, Coco, Gustavo, Elmo, Big Bird=Paco Pico, Abelardo, Óscar el gruñón, Conde Draco, Peggy, Kermit=la rana Gustavo, Peggy (Muppets)? , "
    "Barrio Sésamo (2000)? , Bunny Roberto? , Simón? , Pinky Dinky Doo? , Tickety Toc, Octonautas, Trotro, Pocoyo (Valentina)? , Peppa Pig (Mamá Pig)? , "
    "Los Lunnis de Leyenda, Los Lunnis y los grandes clásicos, Kika Superbruja? , Mia y yo, Lola y Virginia, Los Rober? , Wissper, Pepa la cerdita? , Chip y Patata, "
    "Lunnis (2013)? , Clan Club? , Megatrix (Natalia)? , Megatrix (Alberto Vázquez)? , Qué! nos? , Cuéntame un cuento? , Las tres mellizas (Bruixa Avorrida)=la bruja aburrida, "
    "Nubeluz (Mónica)? , El Club del Chiringuito? , Peque Prado? , Ding Dong? , Zona Megatrix? , Nickelodeon (Bob Esponja)? , Boing? , Disney Channel? , Neox Kidz=Neox Kids, Clan Club Super 3? "
},
"mote_carinoso": {
 1: "cari=cariño, amor=mi amor, cielo=mi cielo, gordi=gordo=gorda=gordito, bebé=bebe=baby, corazón=mi corazón, churri, bombón, nene=nena, guapo=guapa, "
    "chiqui=chiquitín=chiquitina, peque, mi vida, princesa, rey=mi rey=reina",
 2: "tesoro, mi niña=mi niño, amorcito, cariñito, cielito, corazoncito, gordito=gordita, gordo, bichito, cosita=cosa bonita, mi alma, vida mía, chiquitín, chiquitina, "
    "cuqui, bonita=bonito, preciosa=precioso, mi sol=solecito, sol, mi luz, terroncito de azúcar=terrón de azúcar, azúcar? , caramelo, pastelito, magdalena=magdalenita, "
    "pichoncito, pollito, ratoncito, conejito, osito, gatito=gatita, monito, cachorro=cachorrito, pitufo=pitufa, enano=enana, renacuajo, mico, "
    "baby, honey, darling, bae, sweetie, love? , cariño mío, querido=querida, mi media naranja=media naranja, pareja? , churumbel, chato=chata, "
    "mi pequeño=mi pequeña, piojo, piojito, pulguita, nena, chica? , mami? , papi, mamá? , papá? , princeso, principito, campeón=campeona, guapetón=guapetona, "
    "mi rey, mi reina, mi cielo, amor mío, mi vida, peque, pequeñín, tete=tata, cuchi=cuchicuchi, cuchufleta? , pichurri",
 3: "pichurri, cuchi, cucurucho? , cuchufleta, nenito, nenita, tontorrón? , tonto? , bobo=boba, ñoño? , gordo mío, flaco=flaca, morenazo=morena, rubio=rubia, "
    "chino? , calvo? , moreno, pelirrojo? , pecas, mofletes, carrillos? , chicho? , chiquilla, chiquillo, chaval? , chavala? , tronco? , "
    "mi tronco? , colega? , bro, broder? , primo? , tete, tata, chache=chacha, nano=nana, nini? , titi=tita, yayo=yaya, abu, abuelito=abuelita, "
    "zorro? , tigre=tigresa, fiera=fierecilla, leona, gatito, gatita, perrito? , pato=patito, pollito, pajarito, pichón, palomita, mariposita? , lucerito, estrellita, "
    "lucero, luna=lunita, mi estrella, mi niña bonita, mi vida entera, mi todo, mi mundo, mi persona favorita, mi cosa, mi chiquitín, mi bebé, mi peque, "
    "bichito, bicho, gusanito, pulga, pulguita, garbancito, piñoncito, cacahuete, nuez? , fresita, guinda? , cerecita, melocotón? , churrito, rosquilla? , "
    "bollito, pan de Dios? , cielo santo? , ojitos, ojazos, morritos, boquita, manitas? , pies? , "
    "amore, mon amour, chéri=chérie, mein Schatz? , my love, babe, hun, boo, cutie, sugar, baby boo, honeybun? , pumpkin? ",
 4: "cachito de cielo=cachito, pedacito de cielo, trocito de pan? , pedazo de pan, terrón, cuchurrumín, chuchi, chuchito, chocho? , cuqui, cuquito, cuquita, "
    "pocholo=pocholín, pochola, pichi, flaquito=flaquita, gordinflón, gordinflas, regordete, "
    "chato mío, chatín=chatina, chiquirritín, chiquirritina, chiquitito, chiquitita, chiquitirrín? , mi niño chico? , mi chica, mi chico, mi hombre, mi mujer, "
    "parienta? , costilla=mi costilla, media naranja, medio limón? , mi otra mitad, mi alma gemela=alma gemela, mi persona, compañero de vida? , "
    "mi tormento, mi perdición, mi locura, mi pecado? , mi capricho, mi debilidad, mi delirio, mi ilusión, mi alegría, mi felicidad, mi razón de ser, "
    "querubín, angelito, ángel, ángel mío, santito? , diablillo, diablilla, demonio? , trasto, terremoto, torbellino, ciclón, huracán? , "
    "mi rubia, mi morena, mi niña de mis ojos=niña de mis ojos, la niña de mis ojos, ojito derecho, "
    "papito, mamita, mamacita? , papacito, bebito, bebita, nenucco? , muñeca=muñequita, muñeco, nenuco? , barbie? , ken? , "
    "conejita, conejo? , pichona, palomo? , cielo mío, sol mío, luz de mis ojos, alma mía, corazón mío, vidita, mi vidita, amorch? , amorch? ",
 5: "gordi gordi, cuchi cuchi, cuchicuchi, pichurrín, pichurrina, cuchuflí? , chuchurrín? , churrumbelito? , cacho pan, cacho de pan, trozo de pan, "
    "mi tesorito, tesorín, tesoruco? , mi rey mago? , mi príncipe azul=príncipe azul, mi caballero? , mi heroína? , mi superhéroe? , "
    "pocholito, pochito, cuchi, chuli=chulo, chulito, chuliguay? , guapi, guapetón, guapísima, bonica=bonico, maja=majo, majete, majica, "
    "ricura=qué ricura, ricurita, monada, monísimo, monín=monina, mona? , mono? , preciosidad, cosa más bonita=la cosa más bonita, cosica, cosiña=cosiña, "
    "neniña? , miña nena, rulo? , cuco? , pitxurri? , maitia=maite, laztana=laztan, maitea, polita? , txiki, txikito, nena maitia? , bihotza, bihotz, "
    "rei? , rei meu? , amore meu? , carinyo=carinyet, maco=maca, bufó? , xiquet=xiqueta, rei meu (valenciano)? , nena meua, "
    "mi pichoncita, palomita mía, tortolito=tortolita, tórtolo? , mi pajarito, gorrioncito, jilguero? , ruiseñor? , golondrina? , "
    "pastelito de nata, magdalenita, bizcochito, bollicao? , donut? , mi chocolatito, mi chocolate, bomboncito, caramelito, chuche, chuchería? , golosina? "
},
"streaming": {
 1: "Netflix, HBO=HBO Max=Max, Disney+=Disney Plus=Disney, Prime Video=Amazon Prime=Amazon Prime Video=Amazon, Movistar Plus+=Movistar+=Movistar Plus=Movistar, YouTube, Twitch, Spotify, "
    "Apple TV+=Apple TV, Filmin",
 2: "SkyShowtime, Atresplayer=Atres Player, RTVE Play=RTVE, Mitele=Mitele Plus, Rakuten TV=Rakuten, Pluto TV, DAZN, Crunchyroll, Paramount+=Paramount Plus, Peacock, Hulu, "
    "Apple Music, Amazon Music, Deezer, Tidal, SoundCloud, Kick, YouTube Music, YouTube Premium, Facebook Watch, TikTok? , Instagram Live? , "
    "Flixolé, LaLiga+=LaLiga TV, Vodafone TV, Orange TV, Mubi, Starzplay=Lionsgate+, Discovery+, Eurosport Player, GolStadium? , Fubo, Sling, Vimeo, Dailymotion, "
    "Popcorn Time? , Wuaki=Wuaki.tv, Plex, Tubi, Rakuten Viki=Viki, Twitch TV? , Audible, Podimo, Storytel, Ivoox, Apple Podcasts, Google Podcasts? ",
 3: "Sky? , Canal+=Canal Plus, Yomvi, Movistar Lite, Atresplayer Premium, Mitele Plus, 3Cat=3cat, TV3 a la carta? , EITB Nahieran=Primeran, Primeran, À Punt, CanalSur Más? , Telemadrid Play? , "
    "BBC iPlayer, ITVX, Channel 4=All 4, Britbox, Now TV=Now, ARD Mediathek? , ZDF Mediathek? , Arte, RaiPlay, Mediaset Infinity, France.tv, Molotov, Joyn, "
    "Viaplay, Hotstar=Disney+ Hotstar, JioCinema, Zee5, SonyLIV, iQIYI, Tencent Video, Youku, Bilibili, Niconico, U-Next, Abema, TVING, Wavve, Coupang Play, "
    "ESPN+, NBA League Pass, NFL+, F1 TV, UFC Fight Pass, WWE Network, MLB.tv, Formula 1 TV? , MotoGP VideoPass, Movistar Deportes? , Tennis TV, "
    "HBO Go, HBO Now, Disney Channel? , Netflix Kids? , Clan TVE? , Boing? , Kidoodle? , Noggin, Super RTL? , "
    "Shudder, Criterion Channel, Kanopy, Curiosity Stream, Gaia, BritBox, Acorn TV, Sundance Now, AMC+, Hallmark Movies Now? , Crackle, Freevee, Roku Channel, Xumo, "
    "Twitch (Ibai)? , Kick (streamers)? , Trovo, Facebook Gaming, Rumble, Odysee, Floatplane, Nebula, Patreon? , OnlyFans? , "
    "Pandora, iHeartRadio, TuneIn, Napster, Qobuz, Anghami, JioSaavn, Yandex Music, Boomplay, Audiomack, Bandcamp, Last.fm? , Shazam? , Musixmatch? ",
 4: "Quibi, Vine? , Periscope, Meerkat, Mixer, YouTube Gaming, Facebook Live, Google Play Películas=Google TV, iTunes, Microsoft Movies & TV? , Blockbuster? , Videoclub? , "
    "Wuaki.tv, Yomvi Canal+, Movistar Series? , TotalChannel? , Digital+, Canal Satélite Digital, Vía Digital, Ono, Jazztel TV, Imagenio, Orange TV Go, "
    "Filmin (catálogo de autor)? , Flixolé (cine español)? , Acontra+, Nubeox? , Feelmax? , Cinemax? , Movierulz? , Pelisplus? , Pelispedia? , SeriesYonkis=Series Yonkis, Cuevana, "
    "Megaupload? , Series.ly, PelisYonkis? , Ver Series? , PlayStation Vue, Sony Crackle, Hulu + Live TV, YouTube TV, Philo, Vudu, Redbox, "
    "Stadia, GeForce Now, Xbox Cloud Gaming=xCloud, PlayStation Plus Premium, Amazon Luna, Shadow, OnLive, "
    "Discord (directos)? , Clubhouse? , Twitter Spaces, LinkedIn Live, Zoom? , Teams? , Streamlabs? , OBS? , "
    "Wave? , Radio Nacional? , Cadena SER (podcasts)=Podium Podcast, Podium Podcast, Onda Cero Podcast? , Cuonda, Sonora? , Podimo España, Audible España, BookBeat, Nextory, Kobo Plus, Kindle Unlimited",
 5: "Muzu TV? , Joost, Veoh, Justin.tv, Ustream, Livestream, Hitbox, Smashcast, Caffeine, DLive, Picarto, Younow, Bigo Live, LiveMe, Twitcasting, Showroom, Mildom, AfreecaTV=SOOP, "
    "Tencent Music, NetEase Cloud Music, Kugou, Kuwo, QQ Music, Joox, Melon, Genie, Bugs, FLO, Line Music, AWA, Rhapsody, Grooveshark, Rdio, Beats Music, Songza, MixRadio, Zune? , "
    "Moviestarplanet? , Movistar Ficción? , Caixa Fòrum+? , Marca TV? , Teledeporte Play? , Gol Play? , Real Madrid TV, Barça One=Barça TV, Athletic Club TV? , Sevilla FC TV? , "
    "UEFA.tv, FIFA+, Olympic Channel=Olympics.com, Red Bull TV, GCN+, Eurosport (TNT Sports)=TNT Sports, Max Deportes? , Movistar Liga de Campeones? , "
    "Hayu, Topic, Sundance Now, Fandor, Mubi (Go)? , OVID, Cinessance, Tënk, FlixOlé Clásicos? , Retina Latina, Cine.ar=Cine.ar Play, Ondamedia, Claro Video, Blim, Vix=ViX, Pantaya, "
    "Globoplay, Telecine Play, Looke, Paramount+ Brasil? , Star+=Star Plus, Disney+ Star? , Lionsgate+, Starz, Showtime, Epix=MGM+, MGM+, Cinemax Go, Hallmark+, Pure Flix, "
    "Midnight Pulp, RetroCrush, HIDIVE, Funimation, VRV, AnimeLab, Wakanim, Aniplus, Ani-One, Muse Asia, Netflix Anime? "
},
})

MANO["real_madrid"] = {
 1: "Cristiano Ronaldo=Cristiano=CR7=Ronaldo, Vinícius=Vinicius=Vini=Vini Jr=Vinícius Júnior, Mbappé=Mbappe=Kylian Mbappé, Bellingham=Jude Bellingham, Modrić=Modric=Luka Modrić, "
    "Benzema=Karim Benzema, Sergio Ramos=Ramos, Casillas=Iker Casillas=Iker, Raúl=Raúl González, Zidane=Zizou, Kroos=Toni Kroos, Courtois=Thibaut Courtois, Fede Valverde=Valverde",
 2: "Rodrygo, Carvajal=Dani Carvajal, Marcelo, Isco, Asensio=Marco Asensio, Bale=Gareth Bale, Butragueño=Emilio Butragueño=el Buitre, Hierro=Fernando Hierro, Roberto Carlos, "
    "Figo=Luis Figo, Ronaldo Nazário=Ronaldo Nazario=el Fenómeno, Beckham=David Beckham, Kaká, Di María=Ángel Di María, Özil=Ozil=Mesut Özil, Xabi Alonso, Pepe, Varane=Raphaël Varane, "
    "Casemiro, Militão=Militao=Éder Militão, Rüdiger=Rudiger=Antonio Rüdiger, Camavinga=Eduardo Camavinga, Tchouaméni=Tchouameni=Aurélien Tchouaméni, Brahim=Brahim Díaz, Lunin, Nacho=Nacho Fernández, "
    "Lucas Vázquez, Alaba=David Alaba, Mendy=Ferland Mendy, Arda Güler=Arda Guler=Güler, Endrick, Huijsen=Dean Huijsen, Alexander-Arnold=Trent Alexander-Arnold=Trent, Álvaro Carreras=Carreras, "
    "Mastantuono=Franco Mastantuono, Joselu, Hazard=Eden Hazard, Jović=Jovic, Morata=Álvaro Morata, Higuaín=Gonzalo Higuaín=Pipita, Guti, Míchel, Di Stéfano=Alfredo Di Stéfano, Puskás=Ferenc Puskás, "
    "Gento=Paco Gento, Santillana, Juanito, Camacho=José Antonio Camacho, Hugo Sánchez, Redondo=Fernando Redondo, Seedorf, Makelele=Makélélé, Morientes=Fernando Morientes, Míchel Salgado=Salgado, "
    "Helguera, Cannavaro, Van Nistelrooy, Robinho, Sneijder, Robben, Khedira, Coentrão, Arbeloa, Albiol, Callejón, Ceballos=Dani Ceballos, Kovačić=Kovacic, James=James Rodríguez, Danilo, "
    "Ødegaard=Odegaard, Reguilón, Mariano=Mariano Díaz, Kepa, Fran García, Chendo, Sanchís=Manolo Sanchís, Martín Vázquez, Michel? , Amancio, Pirri, Del Bosque=Vicente del Bosque, Stielike, Breitner, Netzer",
 3: "Laudrup=Michael Laudrup, Prosinečki=Prosinecki, Zamorano=Iván Zamorano, Šuker=Suker=Davor Šuker, Mijatović=Mijatovic=Pedja Mijatović, Panucci, Anelka, McManaman=Steve McManaman, Karembeu, "
    "Illgner, Bodo Illgner, Buyo=Paco Buyo, Hagi=Gheorghe Hagi, Schuster=Bernd Schuster, Gordillo, Valdano=Jorge Valdano, Alfonso, Luis Enrique? , Quique Sánchez Flores, Raúl Bravo, "
    "Iván Campo, Solari=Santiago Solari, Savio, Flavio Conceição, Geremi, Pavón=Paco Pavón, Portillo=Javier Portillo, Baptista=Júlio Baptista, Cassano, Owen=Michael Owen, Gravesen, Woodgate, "
    "Samuel=Walter Samuel, Diarra=Mahamadou Diarra, Lass Diarra=Lass, Emerson, Cicinho, Metzelder, Heinze, Drenthe, Saviola, Faubert, Huntelaar, Granero=Esteban Granero, Negredo? , Soldado, "
    "Diego López, Dudek, Adán, Keylor Navas=Keylor, Kiko Casilla, Areola, Illarramendi=Illarra, Sahin=Nuri Sahin, Altintop, Benayoun? , Chicharito=Javier Hernández, Danilo, Theo=Theo Hernández, "
    "Achraf=Achraf Hakimi=Hakimi, Kubo=Take Kubo, Reinier, Rodrigo? , Vallejo=Jesús Vallejo, Odriozola, Llorente=Marcos Llorente, Jesé, Morata, Raúl de Tomás, Borja Mayoral, Oscar Rodríguez? , "
    "Fran Rivera? , Valverde (Uruguay)? , Toni Kroos? , Hazard? , Lucas Silva, Coentrao, Sneijder, Ricardo Carvalho=Carvalho, Lass, Altıntop, Garay=Ezequiel Garay, Gago=Fernando Gago, "
    "Higuaín, Drenthe, Marcelo, Torres? , Morata, Callejón, Carvajal, Nacho, Jesé, Álvaro Arbeloa, Juanfran? , Parejo=Dani Parejo, De la Red=Rubén de la Red, Mata? , Negredo, Javi García, "
    "Valerón? , Munitis, Elvir Baljić? , Petković? , Rojas? , Ronaldo (R9), Owen, Figo, Zidane, Beckham, Woodgate, Samuel",
}

MANO.update({
"tiene_asas": {
 1: "taza=tazas, bolso=bolsos, cesta=cesto, maleta=maletas, cazo, olla=cacerola=cazuela, jarra, bolsa=bolsa de la compra, mochila, cubo, copa=trofeo=copa de Europa, "
    "sartén? , tetera, cafetera, ánfora=vasija",
 2: "bolsa de tela=tote bag=totebag, bolsa de papel, bolsa de plástico, cesta de la compra=cesta del súper, cesto de la ropa=cesto de mimbre, capazo, canasta, carrito? , "
    "maletín, neceser, bolsa de deporte=bolsa de gimnasio, nevera portátil=nevera de playa, fiambrera=tartera, tupper, termo, botijo, jarra de cerveza=jarra de agua, "
    "puchero, cazuela de barro, paellera, wok, freidora, sartén de dos asas, bandeja=bandeja del horno, fuente=fuente de horno, sopera, azucarera, lechera, "
    "cubo de fregar=cubo de la fregona, regadera, papelera? , caja de herramientas, caja de plástico=caja organizadora, cesta de picnic, cesta de Navidad, "
    "trofeo de la Champions=Champions=la Orejona, la Orejona, Copa del Rey, copa de la Liga? , urna, jarrón, cántaro, tinaja, cántara, ánfora griega, "
    "taza del váter? , bidón, garrafa, bombona, cubo de basura con asas, carro de la compra=carrito de la compra=carrito, cochecito? , capazo del bebé=capazo de bebé, maxicosi=silla del coche, "
    "bañera de bebé, orinal, tazón, bol con asas, sopera, tetera japonesa? , samovar, hervidor, jarra de leche, jarra medidora",
 3: "cáliz, grial=Santo Grial, copa del Mundial? , copa Davis=Ensaladera, Ensaladera, copa de la UEFA, Copa América, Stanley Cup? , ánfora romana, crátera, kílix, hidria, "
    "puerta=tirador? , cajón=asa del cajón, armario=asa del armario, ventana=manilla? , coche (asa del techo)=asa del techo del coche, autobús=asa del autobús=barras del bus, metro=asideros del metro, "
    "bañera=asa de la bañera, ducha=asidero de la ducha, váter (asidero)=asideros de baño, piscina (escalera)? , bicicleta? , trineo, carretilla, carro, "
    "balda? , archivador? , caja fuerte? , cofre, baúl, arcón, cesta de mimbre, cesto de pan=panera, panera, frutero? , salvamanteles? , "
    "tabla de cortar=tabla de picar, mortero? , rallador? , colador, escurridor, escurridera, cazo de leche, pote, perola, marmita, caldero, olla exprés=olla a presión, "
    "olla de barro, cazuela de hierro=cocotte, cocotte=Le Creuset, fondue=olla de fondue, crepera, gofrera, raclette, cafetera italiana, tetera de hierro, "
    "mochila escolar=mochila del cole, maleta de mano, trolley, maleta de ruedas, bolsa de viaje, petate, macuto, bandolera=bolso bandolera, cartera=cartera del cole, "
    "shopper, bolso de mano, bolso de playa, capazo de playa, cesta de playa, bolso de paja, saco? , saco de boxeo? , pesa rusa=kettlebell, mancuerna? , barra? , "
    "violín (estuche)=estuche de violín, estuche de guitarra=funda de guitarra, maletín de médico, maletín del ordenador=funda del portátil, caja de pizza? , "
    "caja de tartas=caja de pasteles, caja de zapatos? , cesta del perro? , transportín=transportín del gato, jaula, pecera? , cubo de playa, cubo de hielo? ",
 4: "jarra de cerveza alemana=Maß=jarra de un litro, jarra de vino, porrón? , bota de vino? , botijo de Toledo? , cántaro de Galicia? , olla ferroviaria? , "
    "cesta de vendimia, capazo de esparto, espuerta, sera, angarillas, cuévano, banasta, banasto, cuera? , cesto vasco=otarra, otarra, "
    "Copa de la Reina? , Copa Libertadores, Liga de Campeones (trofeo)=trofeo de la Champions League, Supercopa, Copa del Mundo de Rugby=Webb Ellis, Copa Ryder? , trofeo Larry O'Brien? , "
    "cáliz de Doña Urraca, Santo Cáliz de Valencia=Santo Cáliz, copa de Néstor, vaso campaniforme? , lécito? , ánfora panatenaica, enócoe, pelike, stamnos, olpe, "
    "mug? , taza de desayuno, taza de té, taza de café, taza de consomé=consomé, tazón de leche, taza de Starbucks? , taza de Mr. Wonderful=Mr. Wonderful, "
    "trofeo de tenis=trofeo de Roland Garros? , Copa Mouquetaire? , Copa del Rey de Baloncesto, Copa del Rey de vela? , "
    "piedra de curling=curling, pesa rusa, saco de arena? , martillo de atletismo? , jabalina? , "
    "cestas de Ikea=Frakta=bolsa azul de Ikea, bolsa azul de Ikea, bolsa de Mercadona, bolsa del Primark, bolsa de El Corte Inglés, bolsa reutilizable, "
    "tetera de porcelana, chocolatera, jarra de chocolate, cafetera de émbolo=prensa francesa, cafetera de goteo (jarra)? , termo de café, termo de sopa, "
    "olla de cocido, cazuela de paella? , cazuela de arroz, wok de dos asas, cazo de chocolate, cazo para hervir leche, "
    "orinal de bebé, bacinilla=bacín, palangana, aguamanil, jofaina? , lebrillo, artesa? , barreño, tina, cubo de zinc, cubo de pescador",
 5: "kantharos, kylix, skyphos, cálato? , ritón? , kotyle, anfora Dressel=Dressel, ánfora vinaria, olla gallega de barro? , xarra? , cántaro de Talavera, cántaro de Úbeda, "
    "botijo de Agost, botijo de Lorca? , botijo de la Rambla, pichel, tazón de barro, cuenco con asas, cuenco celta, caldero celta=caldero de Gundestrup, "
    "Copa Jules Rimet, Copa de Europa (antigua), trofeo Teresa Herrera=Teresa Herrera, trofeo Carranza=Carranza, Trofeo Bernabéu? , Trofeo Gamper=Gamper, Copa Intercontinental, "
    "Copa de Ferias, Recopa, Copa Latina, Copa Eva Duarte, Copa del Generalísimo, Pequeña Copa del Mundo, Copa Mitropa, "
    "copa de Ardagh=cáliz de Ardagh, cáliz de Antioquía, Copa de Licurgo, copa Warren, vaso de Portland? , copa de Nestor, Grial de Valencia, "
    "cesto de Lekeitio? , saski? , banasta de pescado, cesta de mimbre de Galicia=goxo? , cesta de castañas, cesta de setas, cesto de huevos, "
    "Kanteen? , Yeti (termo)? , Stanley (taza)=taza Stanley, Contigo? , Chilly's? , Owala? , Hydro Flask? , "
    "tiradores de mueble? , asideros de escalada? , empuñadura? , agarradera, manopla? , asa de Paleta? "
},
"se_recarga": {
 1: "móvil=teléfono, batería, pila=pilas, tarjeta=tarjeta del metro=bono de transporte=abono, mechero=encendedor, coche eléctrico=coche, ordenador=portátil, tablet, "
    "patinete eléctrico=patinete, bici eléctrica, auriculares=AirPods, reloj=smartwatch, power bank=batería externa, cargador? , grapadora",
 2: "tarjeta de prepago=saldo=recarga del móvil, tarjeta regalo, monedero electrónico, bonobús, tarjeta transporte=tarjeta del bus, Bizum? , cuenta=saldo de la cuenta, "
    "pistola=cargador de la pistola=arma=cargador, escopeta, rifle, cartucho de tinta=impresora=cartuchos, tóner, bolígrafo=boli=recambio, pluma=estilográfica, rotulador, "
    "mechero de gasolina=Zippo, encendedor de cocina, vaper=cigarrillo electrónico=vapeador, cachimba? , botella de agua=botella, cantimplora, termo, "
    "dispensador de jabón=jabón, ambientador, perfume=colonia, desodorante? , cápsulas? , cafetera? , depósito=depósito de gasolina, gasolina, deposito del coche, "
    "bombona de butano=bombona, extintor, botella de oxígeno, aire acondicionado (gas)=gas del aire, bombona de buceo, globos de helio? , "
    "Nintendo Switch=Switch, mando=mando de la consola=mando de la Play, Game Boy? , consola portátil, cámara de fotos=cámara, GoPro, dron, linterna, altavoz=altavoz bluetooth, "
    "cepillo de dientes eléctrico, maquinilla de afeitar=afeitadora, depiladora, secador? , aspiradora=aspiradora de mano=Roomba=robot aspirador, taladro=taladro inalámbrico, "
    "energía=pilas (de uno mismo)=las pilas=recargar pilas, uno mismo, el cuerpo=dormir, el alma? , el móvil de la abuela? ",
 3: "Kindle=libro electrónico, auriculares inalámbricos, cascos, ratón inalámbrico=ratón, teclado inalámbrico=teclado, mando de la tele? , mando de Apple TV, "
    "reloj inteligente, pulsera de actividad, anillo inteligente, gafas inteligentes, audífono, implante coclear, marcapasos, bomba de insulina? , glucómetro? , "
    "silla de ruedas eléctrica, scooter de movilidad, motos eléctricas=moto eléctrica, monopatín eléctrico, hoverboard, segway, monociclo eléctrico, "
    "carrito de golf, coche de juguete eléctrico, coche teledirigido=coche RC, juguete, robot de juguete, muñeca interactiva, Furby? , "
    "farolillo solar=luces solares, lámpara solar, lámpara recargable, vela LED, frontal=linterna frontal, walkie-talkie=walkie, radio, "
    "cortacésped eléctrico, desbrozadora, sopladora, motosierra eléctrica, atornillador, amoladora, sierra de calar, pistola de silicona, "
    "batidora inalámbrica, molinillo eléctrico, sacacorchos eléctrico, encendedor de barbacoa, termómetro de cocina? , báscula? , "
    "tarjeta SIM? , saldo de Paypal=PayPal, tarjeta del gimnasio? , tarjeta del comedor, monedero del colegio? , tarjeta de fotocopias, tarjeta de la lavandería, "
    "boli Bic? , pluma Montblanc=Montblanc, cartucho de pluma, mina=minas del portaminas, portaminas, cargador del rifle, munición, flechas? , "
    "cartucho de agua=filtro de agua=jarra Brita=Brita, sifón, SodaStream=máquina de soda, bombona de CO2, cápsula de café? , dispensador de agua, "
    "las baterías=recargar baterías, la mente, la energía, la ilusión? , la paciencia? , el ánimo, el entusiasmo",
 4: "batería del coche, batería de litio, batería de plomo, pila recargable=pilas recargables=Eneloop, pilas AA, pilas AAA, pila de botón, power bank solar, "
    "estación de carga=Powerstation=generador portátil, EcoFlow, Jackery, Tesla Powerwall=Powerwall, batería doméstica, "
    "Tesla, Model 3, Model Y, Zoe=Renault Zoe, Leaf=Nissan Leaf, BYD, Dacia Spring, MG4, i3? , Taycan, Ioniq, "
    "autobús eléctrico, tranvía? , tren de batería, taxi eléctrico, Cabify eléctrico? , Bicing=BiciMAD, Cooltra, Acciona moto, Lime, Dott, Tier, "
    "Apple Pencil, S Pen, lápiz digital, mando de Wii=Wiimote, Joy-Con, DualSense, DualShock, mando de Xbox, Steam Deck, PS Vita, Nintendo DS? , "
    "cámara réflex (batería)=batería de cámara, flash, micrófono inalámbrico, foco LED, aro de luz=anillo de luz, estabilizador=gimbal, "
    "termostato inalámbrico, timbre inteligente=Ring, cámara de vigilancia, cerradura inteligente, detector de humo? , alarma? , "
    "cepillo facial=Foreo, irrigador=irrigador dental, cortapelos=maquinilla de cortar el pelo, cortabarbas, recortadora, plancha de pelo inalámbrica, "
    "vibrador=juguete sexual, Satisfyer, succionador? , "
    "monedero de Starbucks=Starbucks card, tarjeta de cine? , tarjeta del parking? , abono de esquí=forfait, Monedero Mercadona? , cheque restaurante? , "
    "Hucha? , metro de Madrid (tarjeta)=Tarjeta Transporte Público, T-casual=T-usual, T-10, Barik, Mugi, Lazo? , tarjeta Oyster=Oyster, Navigo, Suica, Octopus card",
 5: "condensador, supercondensador, batería de flujo, pila de combustible, célula de hidrógeno, batería de sodio, batería de estado sólido, batería de níquel=NiMH=NiCd, "
    "acumulador, acumulador de calor, termo eléctrico=acumulador de agua, calentador? , estufa de acumulación, ladrillo térmico? , central de bombeo=bombeo hidráulico, embalse (bombeo)? , "
    "satélite? , rover=Perseverance, Curiosity? , Estación Espacial? , sonda? , "
    "Tamagotchi? , Game Boy Color? , Walkman? , Discman? , iPod, MP3, MP4, PDA, BlackBerry, busca? , "
    "pila de Volta, botella de Leyden, batería de Bagdad=pila de Bagdad, "
    "dinamo? , linterna de dinamo=linterna de manivela, radio de manivela, cargador solar, panel solar? , mochila solar, "
    "mechero de plasma, mechero USB, mechero de arco, encendedor de gas=encendedor piezoeléctrico, "
    "fusil? , ballesta? , cañón? , escopeta de cartuchos, revólver, Nerf=pistola Nerf, pistola de agua, pistola de bolas=airsoft, paintball, "
    "estilográfica de émbolo, pluma de cartucho, tintero? , bolígrafo de cuatro colores? , subrayador recargable, rotulador Posca? , "
    "tarjeta bancaria prepago, tarjeta de débito prepago, Revolut? , monedero de criptomonedas? , tarjeta Paysafecard=Paysafecard, tarjeta Google Play=tarjeta de Google Play, tarjeta de iTunes, tarjeta de PlayStation Store=PSN, tarjeta de Steam, Robux, pavos de Fortnite=V-Bucks"
},
"cancion_numero": {
 1: "22 (Taylor Swift)=22, 7 rings, 99 Problems, 1999, 24K Magic, 500 Miles=I'm Gonna Be (500 Miles), 19 días y 500 noches, Mil horas, Diecisiete=17, 3 (Britney Spears)=3, "
    "Nº 5=Mambo No. 5=Mambo número 5=Mambo Number 5=Mambo n 5, 9 to 5, One=1, Seven Nation Army, 21 Guns, Summer of '69",
 2: "Love Me Two Times? , 2 Become 1, 5 Years, 7 Years, 7/11, 8 Mile? , 99 Luftballons=99 globos, 3AM, 4 Minutes, 5 Colours in Her Hair, 25 or 6 to 4, 1985, 2002 (Anne-Marie)=2002, "
    "Hotel California? , Cuatro rosas, Dos hombres y un destino, Tres palabras, Siete vidas, Seis de la mañana? , 10 años, Veinte años, 20 de enero=20 de enero (La Oreja de Van Gogh), "
    "Mil calles llevan hacia ti, Mil horas (Los Elegantes), Un millón de cicatrices, Uno (Gardel)=Uno, Dos gardenias, Tres hojitas madre? , Cinco minutos, Vente pa' ca? , "
    "1 2 3 4 (Feist)=1234=1 2 3 4, 1 2 Step=One Two Step, Seven (Jungkook)=Seven, 7 Things, 4 + 20? , Two Princes, Three Little Birds, "
    "Four Seasons? , Five Hundred Miles, Six Feet Under, Seven Seas of Rhye, Eight Days a Week, Nine Million Bicycles, Ten Summoner's Tales? , "
    "One More Time, Two of Us, Three Lions, Four Five Seconds=FourFiveSeconds, Fifteen, Seventeen? , Nineteen=19 (Paul Hardcastle), 19 (Adele)? , "
    "21 (Adele)? , 25 (Adele)? , 30 (Adele)? , Be My Baby? , Un dos tres María=Uno dos tres María, La 13? , 12 uvas? , Hey Mambo? , "
    "Mamma Mia? , Un millón de amigos? , Mil amores? , Doce cascabeles, Ponle un 10? , Dos hombres y un destino (Bustamante y Bisbal), Te esperaré mil años? , "
    "Contigo en la distancia? , Viva la vida? , Tusa? , 10:35 (Tiësto y Tate McRae)=10:35, 2 On, 4 Words? , 23 (Mike Will)=23, 92 Explorer? , 1-800-273-8255=1-800, "
    "24 Hours? , 24/7? , 100 Years, 100 Million? , 1 Thing, 2 Hearts, 3 Nights, 4 Ever? , 5 Hours, 6 Inch, 7 Seconds, 8 Days a Week? , 9 Crimes",
 3: "Uno de esos días? , Una y otra vez? , Dos (Arde Bogotá)? , Tres semanas? , Cuatro babys=Cuatro Babys=4 Babys, Cuatro estaciones? , Cinco de mayo? , Siete mares? , Ocho y medio? , "
    "Nueve semanas y media? , Diez mil maneras? , Once? , Doce? , Trece? , 15 años=Quinceañera? , Dieciocho? , Veinte mil leguas? , Treinta y tantos? , Cuarenta y veinte? , "
    "Cien gaviotas, 100 años? , Mil pasos, Mil besos? , Un millón de rosas? , 7 de septiembre (Mecano)=Siete de septiembre=7 de septiembre, Hoy no me puedo levantar? , "
    "50 Ways to Leave Your Lover, 867-5309=Jenny, Two Plus Two Equals Five=2 2 5, 1979, 1979 (Smashing Pumpkins), 1901, 1979? , 2000 Light Years Away, 3 Libras, Clocks? , "
    "One Week, Two Weeks, Three Times a Lady, 4th of July, 5:15, 6 Underground, 7 Days, 8 Ball? , 9 Lives? , 10.000 Hours=10000 Hours, 11 Minutes, 12:51, 13 Steps? , "
    "Seven Years in Tibet? , Four Out of Five, Five Years Time? , Six Months in a Leaky Boat, Seven Wonders, Eight Miles High, Nine in the Afternoon, "
    "16 Candles? , 18 and Life, 19th Nervous Breakdown, 20th Century Boy, 21st Century Girl? , 22 Acacia Avenue, 24 Hours from Tulsa? , 25 Minutes, 26 Miles? , "
    "99 Red Balloons, 100 Degrees, 1000 Miles=A Thousand Miles, A Thousand Years, Million Reasons, Billionaire, Trillion? , "
    "Una y mil veces, Dos en la ciudad? , Cuatro veces? , Seis cuerdas? , Ocho segundos? , Todo cambió? , Malamente (Cap. 1)? , La Tortura? , "
    "Volando voy? , Bailando? , Seis de diciembre? , Treinta y tres? , Pa' la 1? , Sobredosis? , Dos copas de más? , 4 Babys (Maluma), 11 PM (Maluma)=11 PM, "
    "Felices los 4, HP? , Una vaina loca? , 0 Sentimientos? , 0 (Quevedo)? , Columbia? , 2:50? , Tití me preguntó? , Monaco? , 25/8 (Bad Bunny)=25/8, 6 Rings? , "
    "Cuatro paredes? , Siete mares (Mecano)? , Mil calles? , Uno más uno=1+1, 3 de abril? , Trece rosas? ",
 4: "Mil vidas (Melendi)? , Tres de mayo? , Dos amigos? , Cinco sentidos? , Siete pecados capitales? , Diez años después? , Quince primaveras? , Veinte añitos? , "
    "Un año más (Mecano)=Un año más, Treinta y nueve grados? , Cuarenta y cinco? , Setenta veces siete? , 110 (Bad Gyal)? , 7 vidas (Melendi)? , "
    "Pa' que retozen? , 1+1=2 (Juanes)? , Mil horas sin ti? , Dos almas? , Cuatro estaciones (Vivaldi)=Las cuatro estaciones, Quinta sinfonía=Quinta de Beethoven, Novena sinfonía=Novena de Beethoven, "
    "Bolero (Ravel)? , Sinfonía n.º 40=Sinfonía 40 de Mozart, Sinfonía n.º 9, Sinfonía n.º 5, 1812 (Chaikovski)=Obertura 1812, Gnossienne n.º 1? , Gymnopédie n.º 1=Gymnopédie, "
    "Opus 1? , Op. 28? , 4'33''=4′33″, 42 (Coldplay)=42, 2000 Miles, 1-2-3 (Gloria Estefan)=1-2-3, 1 2 3 4 (Plain White T's), Two Hearts Beat as One, Eleven? , "
    "7 (Prince)=7, 1999 (Prince), 3 (Prince)? , U2? , 7 Rings, 3005, 32 Flavors, 4 Leaf Clover? , 5 6 7 8, 8 Mile (Eminem), 9 Teen? , 10 Commandments? , "
    "52 Girls, 57 Channels, 69 Tea? , 74–75=74-75, 96 Quite Bitter Beings, 99.9%? , 100 Bad Days, 101 Eastbound? , 409, 505, 1000 Times, 2112, 5150, 7empest? , "
    "8675309? , 8 Letters, 11 Blocks? , 18 (One Direction)=18, 22 (Lily Allen)? , 23 (Jimmy Eat World)? , 24 (Kanye)? , 33? , 34+35, 36? , 39 (Queen)=39, 40 (U2)? , "
    "45 (Shinedown)=45, 46 & 2, 50 Cent? , 60 Miles? , 68? , 77? , 80s Mercedes, 90 Days? , 99 Times? ",
},
})

MANO.update({
"forma_enfadado": {
 1: "cabreado=cabreada, mosqueado=mosqueada, enfadado=enfadada, rebotado=rebotada, de morros=con morros=morros, echando humo, furioso=furiosa, molesto=molesta, "
    "enojado=enojada, de mala leche=con mala leche, quemado=quemada, picado=picada, rabioso=rabiosa, indignado=indignada, irritado=irritada",
 2: "de mal humor=malhumorado=malhumorada, de malas=de mala hostia=con mala hostia, hasta las narices, hasta el moño, hasta los huevos=hasta los cojones, harto=harta, "
    "negro=estar negro=negra, que trina=trinando, que muerde, que echa chispas=echando chispas, que se sube por las paredes=subiéndose por las paredes, fuera de sí, "
    "con el ceño fruncido=ceño fruncido, de uñas, de mala uva, mala uva, con la mosca detrás de la oreja=mosca, ofendido=ofendida, resentido, dolido=dolida, picajoso, "
    "airado=airada, colérico=colérica, iracundo=iracunda, exasperado=exasperada, sulfurado=sulfurada, crispado=crispada, alterado=alterada, encendido=encendida, "
    "desquiciado, histérico=histérica, de los nervios=atacado de los nervios, nervioso=nerviosa, frustrado, amargado, borde, rayado=rayada, con cara de culo? , "
    "hecho una furia=hecha una furia, hecho un basilisco=hecho una fiera=una fiera, como una moto? , como un toro, mosca=estar mosca, picadísimo, cabreadísimo, "
    "chinado=chinada, chungo? , de malas pulgas=malas pulgas, con malas pulgas, tirando platos? , que lo flipa? , con el morro torcido=morro torcido, "
    "enfurruñado=enfurruñada, enfurecido=enfurecida, ofuscado, contrariado=contrariada, disgustado=disgustada, fastidiado=fastidiada, mosqueo=con mosqueo",
 3: "de mala baba=mala baba, con mala baba, de mala sombra, cruzado=cruzada, atravesado=atravesada, torcido? , con el gesto torcido, con cara de pocos amigos, "
    "con la cara larga=cara larga, cara de vinagre, con cara de mala leche, con un humor de perros=humor de perros, de un humor de perros, con un cabreo de narices, "
    "con un cabreo monumental, con un mosqueo de narices, con un mosqueo tremendo, que no hay quien le hable, que no se le puede decir nada, "
    "hecho un energúmeno, hecho una hidra, hecho un demonio, hecho un toro, hecho un ogro, como un ogro, como un perro? , como una olla exprés, a punto de explotar, "
    "que revienta, reventado=reventada? , que se lo llevan los demonios=se lo llevan los demonios, que se lo llevan los diablos, con los cables cruzados=cruzársele los cables, "
    "salido de sus casillas=fuera de sus casillas, perdiendo los papeles, perder los nervios, de los nervios, hasta la coronilla, hasta las cejas, hasta el gorro, "
    "con el morro=morrudo? , con hocico? , con jeta? , de morritos? , con el moco caído? , enfadica, gruñón=gruñona, cascarrabias, quisquilloso, susceptible, "
    "picado como un mono? , como un mono, como un basilisco, como un miura, como una víbora, como un tigre, rojo de ira=rojo como un tomate? , echando espumarajos, "
    "echando pestes, echando sapos y culebras, jurando en arameo, cagándose en todo, cagándose en la leche, poniendo el grito en el cielo, tirándose de los pelos",
 4: "emberrinchado=emberrinchada, con un berrinche=berrinche, con una pataleta=pataleta, con una rabieta=rabieta, con un pronto=pronto, con un ataque de cuernos? , "
    "atufado=atufada, amoscado=amoscada, escamado=escamada, mohíno=mohína, amohinado, enojón, bravo=brava (Hispanoamérica), emputado=emputada, encabronado=encabronada, "
    "enchilado=enchilada, sacado de onda? , caliente=estar caliente (Argentina)? , calentito? , re caliente? , chivo=estar chivo? , con la cachucha volteada? , "
    "con un rebote de narices, rebotadísimo, mosqueadísimo, quemadísimo, hasta el mismísimo, hasta los mismísimos, hasta el último pelo, hasta la médula, "
    "de uñas como un gato, con los pelos de punta? , con el estómago revuelto? , con un nudo en el estómago? , con la sangre hirviendo=hirviéndole la sangre, "
    "con la vena hinchada=se le hincha la vena, con la vena del cuello? , echando fuego por los ojos=echando fuego, echando rayos, echando chispas por los ojos, "
    "más quemado que la pipa de un indio=más quemado que el palo de un churrero, más mosqueado que un pavo en Nochebuena, más negro que el carbón? , "
    "con un globo? , de mala gaita, de mala cara, de malísimo humor, con ganas de matar a alguien=con ganas de matar, homicida? , asesino? , "
    "furibundo=furibunda, rabioso perdido, fuera de quicio=sacado de quicio, desquiciado perdido, endemoniado, poseído? , frenético=frenética, exaltado=exaltada",
 5: "cabreo=con un cabreo, rebote, mosqueo, mala leche, mala hostia, mala uva, mala baba, malhumor=mal humor, ira, rabia, furia, cólera, enojo, enfado, berrinche, pataleta, "
    "torcer el morro, poner morros, poner hocico, poner jeta, fruncir el ceño, apretar los dientes, rechinar los dientes, dar un portazo=portazo, tirar los trastos, "
    "picárselas, rebotarse, mosquearse, cabrearse, encabronarse, emputarse, encolerizarse, enfurecerse, sulfurarse, exaltarse, alterarse, crisparse, irritarse, "
    "subirse por las paredes, salirse de sus casillas, perder los estribos, ponerse hecho un basilisco, ponerse como una fiera, ponerse negro, ponerse rojo, "
    "estar que fuma en pipa? , estar que bufa=bufando, estar que brama=bramando, estar que rabia, estar que hierve=hirviendo, estar que arde=ardiendo, estar que se sube por las paredes, "
    "de chinches, de malas pulgas, de pulgas? , de perros, de mil demonios, de los mil demonios, con la escopeta cargada, con el hacha en alto? , en pie de guerra, "
    "en modo Hulk=Hulk, modo diablo? , modo Karen? , como Hulk, como el increíble Hulk, como Donald (el pato)=el pato Donald, como Gruñón=Gruñón, como el Grinch? , "
    "rabioso como un perro con rabia? , como un toro bravo, como un miura, como un león enjaulado, como un oso con resaca? , como un gato panza arriba, "
    "cagüentó? , cagüendiez=me cago en diez, me cago en la mar, me cago en la leche, me cago en todo, me cago en Dios? , mecachis, jolines? , jopé? , ostras? , rediez, recórcholis"
},
"museo": {
 1: "Museo del Prado=el Prado=Prado, Louvre=Museo del Louvre=el Louvre, Guggenheim=Museo Guggenheim=Guggenheim Bilbao, Reina Sofía=Museo Reina Sofía, Thyssen=Museo Thyssen=Thyssen-Bornemisza, "
    "Museo Británico=British Museum, Museos Vaticanos=Museo Vaticano, MoMA=Museo de Arte Moderno, Museo Picasso, Museo Dalí=Teatro-Museo Dalí, Museo del Jamón, Museo de Cera=Madame Tussauds",
 2: "Orsay=Museo de Orsay, Metropolitan=Met=Museo Metropolitano, Uffizi=Galería Uffizi, Rijksmuseum, Museo Van Gogh, Hermitage, National Gallery, Tate Modern=Tate, Centro Pompidou=Pompidou, "
    "Museo Egipcio=Museo Egipcio de El Cairo, Museo de Pérgamo=Pérgamo, Museo Arqueológico Nacional=MAN, Museo Naval=Museo Naval de Madrid, Museo del Ejército, Museo de Ciencias Naturales, Museo del Romanticismo, "
    "Museo Sorolla, Museo Lázaro Galdiano, Museo de América, Museo del Traje, Museo Cerralbo, CaixaForum, Museo Nacional de Arte de Cataluña=MNAC, MACBA, Fundació Miró=Fundación Miró, "
    "Museo Picasso de Málaga, Centre Pompidou Málaga, Museo Carmen Thyssen, Museo de Bellas Artes de Bilbao, Museo de Bellas Artes de Sevilla, Museo de Bellas Artes, "
    "Ciudad de las Artes y las Ciencias=Museo de las Ciencias, Museo de la Ciencia=CosmoCaixa, Museo del Ferrocarril, Museo del Real Madrid=Tour del Bernabéu, Museo del Barça=Camp Nou Experience, "
    "Museo Chillida Leku=Chillida Leku, San Telmo=Museo San Telmo, Eureka Zientzia Museoa=Eureka, Museo Marítimo, Museo Naval de San Sebastián? , Aquarium? , "
    "Museo Nacional de Escultura, Museo Romano de Mérida=Museo de Arte Romano, Museo de Altamira=Altamira, Atapuerca=Museo de la Evolución Humana, Museo Sefardí, Museo del Greco, "
    "Museo Nacional de Antropología, Museo de Historia de Madrid, Museo Casa de la Moneda, Museo Tiflológico? , Museo de la Ilusión=Museo de las Ilusiones, Museo del Chocolate, Museo del Videojuego, "
    "Museo de la Inquisición? , Museo Cristóbal Balenciaga=Museo Balenciaga, Museo del Vino=Vivanco, Museo Würth, Museo de la Paz de Gernika? , Museo Vasco, Bellas Artes de Álava? , Artium, "
    "Museo Smithsoniano=Smithsonian, Museo de Historia Natural=Natural History Museum, Museo de Ciencia de Londres=Science Museum, Victoria and Albert=V&A, Museo del Holocausto, Yad Vashem, "
    "Museo de Anne Frank=Casa de Anne Frank, Museo Munch, Museo de Acrópolis=Museo de la Acrópolis, Museo de Arte Moderno de San Francisco? , Getty=Museo Getty, Guggenheim Nueva York, "
    "Museo Nacional de Antropología de México, Museo Frida Kahlo=Casa Azul, Museo de Oro=Museo del Oro, Museo Larco, MALBA, Museo de Bellas Artes de Buenos Aires",
}
})

MANO["extincion"] = {
 1: "panda=oso panda=panda gigante, lince ibérico=lince, tigre, elefante, rinoceronte, oso polar, gorila, orangután, ballena azul=ballena, tortuga marina=tortuga, "
    "koala, guepardo, leopardo de las nieves, lobo ibérico? , águila imperial=águila imperial ibérica, ajolote",
 2: "chimpancé, bonobo, leopardo, león, jaguar, jirafa, hipopótamo, elefante africano, elefante asiático, rinoceronte negro, rinoceronte blanco, rinoceronte de Java, rinoceronte de Sumatra, "
    "tigre de Bengala, tigre de Sumatra, tigre siberiano=tigre de Amur, oso pardo=oso pardo cantábrico, foca monje=foca monje del Mediterráneo, vaquita marina=vaquita, "
    "quebrantahuesos, urogallo=urogallo cantábrico, visón europeo, desmán ibérico=desmán de los Pirineos, tortuga mora, tortuga boba, tortuga laúd, tortuga carey, "
    "tiburón blanco=gran tiburón blanco, tiburón ballena, tiburón martillo, manta raya=mantarraya, pez sierra, atún rojo, anguila=anguila europea, esturión, "
    "pingüino africano, pingüino emperador? , frailecillo, kakapo, cóndor=cóndor de California=cóndor andino, buitre negro, alimoche, avutarda, "
    "oso malayo, oso andino=oso de anteojos, panda rojo, pangolín, okapi, dugongo, manatí, delfín del Ganges? , delfín del Yangtsé? , orca? , cachalote, "
    "lémur, aye-aye, tarsero? , gibón, mono araña, tití=tití cabeza de algodón, tapir, armadillo gigante, oso hormiguero gigante, lobo de crin? , "
    "gaviota de Audouin? , cerceta pardilla, malvasía cabeciblanca, porrón pardo, ganga? , alondra ricotí, "
    "salamandra gigante, cocodrilo del Orinoco=cocodrilo, lobo ibérico=lobo, abeja=abejas, nutria gigante=nutria, delfín de río=delfín del Ganges=delfín del Yangtsé=baiji=delfín, rana dorada? , gavial, dragón de Komodo, iguana de Fiyi? , camaleón? , coral=arrecife de coral, abeja? ",
}

MANO["utensilio_cocina"] = {
 1: "sartén, olla=cacerola, cazo, cuchillo, cuchara=cucharón, tenedor, espátula, batidora, colador, rallador, abrelatas, sacacorchos, tabla de cortar=tabla de picar=tabla, "
    "pelador=pelapatatas, cuchara de palo=cuchara de madera, tijeras",
 2: "espumadera, pinzas=pinzas de cocina, varillas=batidor=batidor de varillas, rodillo=rodillo de amasar, mortero=almirez, exprimidor, escurridor=escurridera, embudo, "
    "cazuela=cazuela de barro, paellera, wok, olla exprés=olla a presión, cafetera, tetera, hervidor, tostadora, microondas, horno, freidora=freidora de aire=airfryer, "
    "Thermomix=robot de cocina, licuadora, picadora, minipimer, báscula=báscula de cocina=peso, vaso medidor=jarra medidora, cucharas medidoras, molde=molde de bizcocho, "
    "bandeja de horno, fuente=fuente de horno, bol=cuenco, ensaladera, sacacorchos? , abrebotellas=abridor, cascanueces, prensa ajos=prensaajos, mandolina, "
    "brocha=pincel de cocina, manga pastelera, lengua=lengua de silicona=espátula de silicona, cuchillo jamonero, chaira=afilador, cuchillo cebollero, hacha=cuchilla=macheta, "
    "plancha=plancha de cocina, parrilla, grill, sandwichera, gofrera, crepera, yogurtera, panificadora, termómetro=termómetro de cocina, temporizador=reloj de cocina, "
    "papel de aluminio=papel albal, papel film=film transparente, papel de horno, trapo=paño de cocina, manopla=manopla de horno=agarrador, salvamanteles, "
    "salero, pimentero, molinillo=molinillo de pimienta, aceitera, vinagrera, azucarera, quesera? , panera, frutero, especiero, tarros, tupper=táper, fiambrera",
 3: "puntilla, cuchillo de sierra=cuchillo de pan, cuchillo santoku=santoku, cuchillo de chef, cuchillo de pescado, cuchillo de queso, deshuesador, descorazonador=vaciador, sacabolas, "
    "pinzas de barbacoa, pinzas de servir, cucharón de sopa=cazo de servir, cucharón de salsa, espátula de pescado, paleta, rasqueta=raspador, espátula de pastelería, "
    "rejilla, colador chino=chino, tamiz=cedazo, estameña, escurreverduras=centrifugadora de ensalada, centrifugadora de lechuga, pasapurés, triturador, molinillo de café, "
    "molde de magdalenas, molde de silicona, molde desmontable, flanera, quesera, cortapastas=cortagalletas, rodillo de pizza=cortapizzas, pala de pizza, piedra de pizza, "
    "olla de cocción lenta=slow cooker, cocotte, olla de hierro, cazo de leche, sartén de hierro, sartén antiadherente, sartén para tortilla=sartén de tortilla, paellera de hierro, "
    "vaporera=vaporera de bambú, cesta de vapor, fondue, raclette, olla de fondue, wok de hierro, tajín, mortero de granito, molcajete, "
    "pelador de juliana, espiralizador=cortador espiral, picador de cebolla, rebanadora=cortafiambres, cortafiambres, loncheadora, jamonero=soporte jamonero, "
    "batidora de vaso, batidora de varillas=amasadora=KitchenAid, amasadora, picadora de carne, envasadora al vacío=envasadora, deshidratador, sifón=sifón de nata, "
    "cuchara de helado=bola de helado=sacabolas de helado, abrelatas eléctrico, descorchador=descorchador de palanca, enfriador de vino? , cubitera, coctelera, colador de cóctel, "
    "medidor de espaguetis, pinzas de espaguetis, cuchara de pasta, escurridor de pasta, máquina de pasta=máquina para hacer pasta, cortador de huevo=cortahuevos, huevera, "
    "termómetro de horno, termómetro de azúcar, soplete=soplete de cocina, quemador, salamandra, trinchante=tenedor trinchante, ralladora de queso? , microplane",
 4: "mandolina japonesa=benriner, cuchillo deba, cuchillo usuba, cuchillo yanagiba, cuchillo nakiri, cuchillo de deshuesar, cuchillo de filetear, cuchillo de ostras=abreostras, abreostras, "
    "tenedor de marisco=pinzas de marisco, cascamariscos, tijeras de marisco, tijeras de pescado, tijeras de aves, desescamador=escamador, pinzas de espinas, "
    "colador de té=infusor, bolsa de manga pastelera? , boquillas de manga=boquillas, rodillo de fondant, alisador de fondant, tornillo de repostería? , giradiscos? , base giratoria=giratorio de tartas, "
    "aro de emplatar=aro de cocina, molde de flan, molde de bundt=molde de rosca, molde de plum cake, molde de cupcakes, molde de bombones, molde de hielo=cubitera de silicona, "
    "papel sulfurizado, estameña de queso, gasa? , cuerda de bridar=hilo de cocina, aguja de mechar, jeringa de marinar=inyector de sabor, mechador, "
    "olla de barro=puchero, perol, marmita, caldero, tartera, chocolatera, cazo de chocolate, sartén de crepes, sartén de paella valenciana? , "
    "plancha de asar, comal, parrilla de piedra, piedra volcánica, salamandra profesional, horno holandés=dutch oven, horno de leña? , horno Josper? , "
    "Roner=roner, Sous vide=sous-vide=cocción al vacío, Thermomix TM6, Mambo=Cecotec Mambo, Monsieur Cuisine, Moulinex, Instant Pot, olla GM? , "
    "pesa de cocina digital, balanza, medidor de grasa? , separador de grasa, separador de huevos, batidor de huevos, varilla de mano, batidor de muelle, "
    "cuchara perforada=cuchara de agujeros, cazo de freír=araña=cesta de freír, araña, cesta de fritura, rejilla de enfriar, rejilla de horno, "
    "afilador de cuchillos, piedra de afilar=piedra de agua, bloque de cuchillos=taco de cuchillos, barra magnética=imán de cuchillos",
 5: "cuchillo honesuki, cuchillo kiritsuke, cuchillo gyuto, cuchillo sujihiki, cuchillo petty, cuchillo bunka, chuchillo de mondar? , cuchillo mezzaluna=mezzaluna=media luna, "
    "chitarra=chitarra para pasta, ravioli cutter=cortador de raviolis, carrucola? , garganelli board? , tabla de ñoquis, sello de pasta? , "
    "molinillo de pasapurés=passe-vite, chinois? , étamine, bain-marie=baño maría, cazo para baño maría, chafing dish=calientaplatos, "
    "mandolina de Benriner, ralladora de parmesano=ralladora rotativa, ralladora de jengibre, ralladora de wasabi=oroshigane, suribachi, surikogi, tamagoyaki=sartén de tamagoyaki, "
    "takoyaki=placa de takoyaki, donabe, hangiri, makisu=esterilla de sushi, shamoji=pala de arroz, olla arrocera=arrocera=rice cooker, "
    "tandoor, karahi, tawa, idli? , dosa? , metate, molcajete y tejolote, comal de barro, tortillera=prensa de tortillas, "
    "cuscusera, tajine de barro, cezve=ibrik, samovar, moka, prensa francesa=cafetera de émbolo, V60, Chemex, AeroPress, sifón japonés, espumador de leche=espumador, "
    "boleador? , mondador? , pelador de espárragos, quitapepitas? , despipador de cerezas=deshuesador de cerezas, pelador de mango, cortador de piña, sacacorazones de manzana, "
    "salamandra de gratinar, mandolina de trufa=laminador de trufa, rallador de nuez moscada, molinillo de sal, mortero de mármol, almirez de bronce, "
    "olla de cobre, cazo de cobre, cazo de mermelada, cazo de caramelo, termómetro de caramelo, rejilla de pastelería, brocha de silicona, rascador de masa=rasqueta de panadero, "
    "banneton=cesto de fermentación, lame=cuchilla de panadero, piedra de horno, pala de panadero, tabla de amasar, cuchilla de panadero"
}

MANO.update({
"tiene_numeros": {
 1: "reloj, calendario, dado=dados, mando=mando de la tele, DNI, ascensor, sudoku, teléfono=móvil, calculadora, teclado, matrícula=coche, billete=billetes, moneda=monedas, "
    "regla, termómetro, báscula, libro (páginas)=libro, camiseta de fútbol=camiseta, tarjeta de crédito=tarjeta, casa=portal=número de la casa, lotería=décimo",
 2: "despertador, cronómetro, microondas, horno, lavadora, cajero, tarjeta del banco, cuenta del banco=IBAN, código postal? , pasaporte, carné de conducir, ticket=tique=recibo, "
    "factura, cheque, código de barras, código QR? , etiqueta=precio, menú=carta=la carta, mapa=coordenadas? , autobús=línea del bus, metro=línea de metro, tren=vagón, avión=asiento, "
    "billete de avión=tarjeta de embarque, entrada=entrada de cine=butaca, taquilla, puerta=número de puerta, habitación de hotel=hotel, buzón, carretera=autopista, señal de velocidad=señal, "
    "kilómetro=punto kilométrico, cuentakilómetros=velocímetro, salpicadero, termostato, mando del aire, caja fuerte=candado de números=candado, cerradura de combinación, "
    "bingo=cartón de bingo, ruleta, cartas=baraja, dominó, parchís, Monopoly, Uno, billar=bolas de billar, diana=dardos, marcador=marcador del partido, dorsal, "
    "camiseta de baloncesto, jersey? , cinta métrica=metro, flexómetro, transportador=transportador de ángulos, escuadra, cartabón, jeringuilla, probeta, vaso medidor, "
    "receta? , calendario de Adviento, agenda, cuaderno? , examen=nota, boletín de notas=notas, carnet de biblioteca, carnet de estudiante, "
    "matrícula de la moto, bastidor? , reloj de cuco, reloj de pared, reloj de arena? , cuenta atrás, Nochevieja=reloj de la Puerta del Sol, campanadas",
 3: "tabla periódica, tabla de multiplicar, ábaco, regla de cálculo, partitura? , pentagrama? , guitarra (trastes)? , piano? , teléfono de disco=teléfono antiguo, "
    "caja registradora, datáfono, TPV, máquina de tabaco, máquina expendedora, parquímetro, taxímetro, surtidor, contador de la luz, contador del agua, contador del gas, "
    "tensiómetro, pulsioxímetro, glucómetro, balanza, báscula de baño, peso de cocina, termómetro de cocina, higrómetro, barómetro, altímetro, brújula? , GPS? , "
    "metrónomo, sintetizador, mesa de mezclas, ecualizador, radio=dial, sintonizador, tele=canales, mando de la consola? , consola? , "
    "teclado numérico, Excel=hoja de cálculo, factura de la luz, nómina, extracto bancario, declaración de la renta=renta, libro de familia, partida de nacimiento, "
    "pasaporte (número), carnet de la Seguridad Social=tarjeta sanitaria, tarjeta SIM=PIN, PIN, contraseña? , Wi-Fi=router, código del portal=portero, telefonillo, "
    "camiseta de Messi=Messi (10), dorsal del ciclista=ciclista, coche de F1=Fórmula 1, moto de MotoGP=MotoGP, camiseta de la NBA, número de la suerte? , "
    "carta de Pokémon=cartas de Pokémon, cromos, álbum de cromos, Uno (cartas), Rummikub, Yahtzee, Catan, Bingo, Quiniela, Euromillones, Primitiva, Bonoloto, cupón de la ONCE=ONCE, "
    "billete de 50=billete de 50 euros, moneda de 2 euros, peseta, duro, "
    "calendario maya? , calendario chino? , reloj de sol, reloj atómico, Big Ben, reloj de la Puerta del Sol=Puerta del Sol, reloj astronómico de Praga, "
    "Matrix? , código Morse? , código binario=binario, ordenador? , chip? , pulsera de un hospital=pulsera, pulsera del todo incluido, número de la Seguridad Social",
 4: "dado de rol=dado de 20 caras=D20, dados de póker, ruleta rusa? , tómbola, rifa=papeleta, boleto, número de lotería de Navidad=lotería de Navidad, Gordo, "
    "cartón de la ONCE, rasca y gana=rasca, Lotto? , tragaperras, máquina del millón, pinball, futbolín? , diana de dardos, tiro con arco=diana, bolos (marcador), "
    "jugadores de baloncesto, dorsales de maratón, coche de carreras, caballo de carreras=caballo, galgo? , boxeador? , ring? , asaltos=round, "
    "nivel=nivel de burbuja? , termómetro de mercurio, termómetro de oído, báscula de pesar bebés, cinta de sastre, metro de carpintero, pie de rey=calibre, micrómetro, "
    "transportador de ángulos, compás? , calculadora científica, calculadora gráfica, ábaco japonés=soroban, quipu, "
    "calendario de pared, calendario de mesa, calendario perpetuo, almanaque, calendario zaragozano=Zaragozano, agenda escolar, planificador, "
    "dial de la radio, dial de la caja fuerte, combinación, teléfono rojo? , móvil Nokia? , busca, contestador, "
    "cartel de la gasolinera=precio de la gasolina, cartel de rebajas, etiqueta de ropa=talla, talla de zapato=zapato, talla del sujetador=sujetador, "
    "botella de vino (añada)=añada, lata (fecha de caducidad)=fecha de caducidad, yogur (caducidad), huevo (código)=huevos, carne (código)? , "
    "matrícula de barco=barco, avioneta=matrícula del avión, tren AVE (número de tren), billete de tren, abono transporte, ticket del parking, "
    "portal de la casa, piso=número de piso, ascensor (botones), buzón (número), placa de calle? , kilómetro cero=Kilómetro Cero, mojón=hito kilométrico",
 5: "tabla de logaritmos, nomograma, regla de cálculo circular, astrolabio, sextante, cuadrante, teodolito, transportador náutico, carta náutica, "
    "código ISBN=ISBN, código EAN=EAN, número de serie, número de bastidor=VIN, IMEI, dirección IP=IP, MAC, CUPS? , NIE, NIF, CIF, NUSS, número de afiliación, "
    "partida de bautismo? , cédula, tarjeta de residencia=TIE, matrícula diplomática, matrícula histórica, placa de taxi=licencia de taxi, VTC? , "
    "diagrama de Venn? , gráfico, estadística, encuesta, sondeo, tabla de clasificación=clasificación, Liga (tabla), quiniela de fútbol, 1X2, "
    "partitura con compases? , metrónomo de péndulo, cifrado de acordes? , bajo cifrado, "
    "dígito de control, código de verificación, código de seguridad=CVV, token del banco=coordenadas bancarias=tarjeta de coordenadas, "
    "cuadrado mágico, Kakuro, Kenken, Nonograma? , crucigrama numérico, Mastermind, Sumas? , Cuatro en raya? , "
    "horario de trenes=horario, tabla de mareas=mareas, efemérides, lista de la compra? , libro de recetas (gramos)=receta, prospecto=prospecto del medicamento, "
    "caja de medicamentos=medicamento, lote, código nacional del medicamento, código del CN, receta electrónica, "
    "Pi=número pi? , ecuación? , fórmula? , Fibonacci? , Matrix (código)? , Lost (4 8 15 16 23 42)=Lost, 42 (Guía del autoestopista)? , 007=James Bond? "
},
"se_hereda": {
 1: "casa=piso=vivienda, dinero, joyas=anillo=collar, apellido=apellidos, ojos=color de ojos=ojos azules, pelo=color de pelo, terreno=finca=tierras, coche, deudas=deuda, "
    "enfermedad=enfermedades, genes, el trono=trono=corona, la calvicie=calvicie, ropa, reloj",
 2: "herencia, patrimonio, empresa=negocio, acciones, cuadros=obras de arte=arte, muebles, vajilla=cubertería=porcelana, cartas? , libros, fotos=fotografías=álbum de fotos, "
    "receta=recetas=recetas de la abuela, tradiciones=costumbres, carácter=mal genio=genio, personalidad, la altura=estatura, nariz, sonrisa, pecas, hoyuelos, "
    "lunares, alergias, diabetes, hemofilia, daltonismo, cáncer=predisposición al cáncer, colesterol, miopía, hipertensión, enfermedad genética, Alzheimer? , "
    "título=título nobiliario, marquesado, condado, ducado, cargo? , escudo=escudo de armas, apellido compuesto, nombre=nombre del abuelo, "
    "ropa de los hermanos=ropa del hermano mayor, juguetes=juguetes de los primos, libros de texto, uniforme del cole, bicicleta, cuna=cochecito? , "
    "abrigo de piel? , vestido de novia, mantilla, mantón de Manila, peineta, alianza=anillo de compromiso=anillo de boda, medalla=medalla de oro, crucifijo? , "
    "reloj del abuelo=reloj de bolsillo, mechero del abuelo? , pluma=estilográfica, gafas? , gafas, bastón, pipa, mascota=perro=gato, "
    "manías=tics, gustos? , acento? , la religión=religión, ideología? , equipo de fútbol=ser del Athletic=ser del Madrid, rencor=enemistades=rencillas, "
    "cuenta corriente=cuenta bancaria, plan de pensiones? , seguro de vida? , hipoteca, local=local comercial, nave, garaje=plaza de garaje, trastero, casa del pueblo, "
    "masía=caserío, cortijo, viñedo=viñas, olivar=olivos, ganado, tierras de cultivo, bosque? , barco, mascota=perro=gato? ",
 3: "caserío (Euskadi)=baserri, pazo, casona, palacio, castillo, ático? , apartamento en la playa, chalet, parcela, solar, huerto, bodega, "
    "colección de sellos=sellos, colección de monedas=monedas, colección de discos=discos=vinilos, biblioteca, colección de arte, antigüedades, "
    "Rolex, joyas de la familia=joyas de la abuela, diadema=tiara, pendientes de la abuela, broche, camafeo, relicario, rosario, "
    "secreto de familia=secretos, receta secreta, fórmula secreta (Coca-Cola)? , marca=empresa familiar, bodega familiar, panadería familiar, bar=restaurante familiar, "
    "puesto de trabajo=plaza=trabajo del padre, licencia de taxi=taxi, farmacia=licencia de farmacia, estanco=licencia de estanco, administración de lotería, notaría? , "
    "derechos de autor=derechos de autor de un libro=royalties, patentes, propiedad intelectual, marca registrada, "
    "contraseñas=cuentas digitales=perfil de Facebook? , criptomonedas=bitcoins, fotos del móvil? , cuenta de Netflix? , "
    "rasgos=rasgos físicos, grupo sanguíneo=sangre, RH, ADN, cromosomas, mitocondrias=ADN mitocondrial, mutación=mutaciones, síndrome? , fibrosis quística, "
    "talasemia, anemia falciforme, Huntington=Corea de Huntington, distrofia muscular, X frágil, hemocromatosis, migraña, depresión? , ansiedad? , adicción? , "
    "talento=talento musical, oído musical=oído, mano para la cocina? , inteligencia, la mala suerte? , la maldición? , el karma? , un trauma? , "
    "trono de España=Corona de España=Corona, princesa de Asturias=Leonor, títulos de la Casa Real? , Casa de Alba=duquesa de Alba, Grandeza de España",
 4: "lengua materna=idioma, euskera? , catalán? , gallego? , apellido vasco? , mote=apodo familiar=apodo, casa del pueblo con huerta, "
    "tapiz, reloj de pie, reloj de cuco, espejo antiguo, arcón=baúl, cómoda de la abuela, mesa camilla, piano=piano de la abuela, máquina de coser=Singer, "
    "costurero, ajuar, sábanas bordadas, mantelería, encajes, puntillas, mantón, traje regional=traje típico=traje de fallera, traje de flamenca, traje de lagarterana, "
    "escopeta=escopeta de caza, navaja=navaja del abuelo, herramientas=herramientas del abuelo, caja de herramientas, banco de carpintero, "
    "barca, velero, coche clásico=coche antiguo, moto antigua, Vespa, Seat 600=600, tractor, carro, "
    "nicho=panteón=tumba, cementerio? , sepultura, columbario, cenizas? , "
    "silla de un club=asiento del Bernabéu=abono del Madrid=abono de temporada=carnet de socio, número de socio, palco, "
    "derecho a voto? , nacionalidad=ciudadanía, la nacionalidad española, el pasaporte? , doble nacionalidad, ciudadanía italiana=nacionalidad italiana, "
    "trauma generacional, maltrato? , pobreza? , clase social? , privilegio? , estatus=posición social, contactos? , enchufe? , "
    "dinastía, linaje, estirpe, sangre azul, nobleza, hidalguía, señorío, mayorazgo, feudo, vasallos? , "
    "el Imperio? , el reino, el ducado de Lugo? , el condado de Barcelona? , Corona de Aragón? , trono británico? , trono de Hierro? , Trono de Hierro, "
    "la Fuerza? , anillo de Sauron=Anillo Único, varita de saúco? , capa de invisibilidad=capa de invisibilidad de Harry Potter, espada=espada de la familia, Excalibur? ",
 5: "legítima, mejora, usufructo, nuda propiedad, legado, fideicomiso, censo? , foro? , renta vitalicia, pensión de viudedad, pensión de orfandad, "
    "impuesto de sucesiones=sucesiones? , testamento? , codicilo? , herencia yacente, bienes gananciales? , "
    "bienes raíces, fincas rústicas, coto de caza, pazo gallego, casa solariega, solar familiar, casa de indianos, "
    "Fondo de inversión, cartera de valores, bonos del Estado, letras del Tesoro, depósito a plazo, oro=lingotes de oro, joyas de oro, monedas de oro, "
    "deuda del Estado? , déficit? , problemas? , conflictos? , guerras? , fronteras? , "
    "gen BRCA=BRCA, gen de la calvicie, gen del pelo rojo=MC1R, dominante, recesivo, ligado al sexo, autosómico, alelos, epigenética, "
    "polidactilia, sindactilia, lóbulo de la oreja pegado, enrollar la lengua=lengua en U, pico de viuda, hoyuelo en la barbilla, ojos de distinto color=heterocromía, "
    "mancha mongólica? , vitíligo? , psoriasis, dermatitis atópica, celiaquía, intolerancia a la lactosa, asma, glaucoma, cataratas congénitas, sordera congénita, "
    "porfiria, enfermedad de Fabry, Tay-Sachs, fenilcetonuria, Marfan=síndrome de Marfan, Ehlers-Danlos, osteogénesis imperfecta, acondroplasia, "
    "corona de los Habsburgo=mandíbula de los Habsburgo=prognatismo de los Austrias, hemofilia de la reina Victoria, porfiria de Jorge III"
},
"neceser": {
 1: "cepillo de dientes, pasta de dientes=dentífrico, peine, desodorante, champú, gel=gel de ducha, crema=crema hidratante=hidratante, maquillaje, colonia=perfume, cepillo=cepillo del pelo, "
    "cuchilla=maquinilla de afeitar, espuma de afeitar, pinzas, cortaúñas, compresas=tampones",
 2: "hilo dental, enjuague bucal=colutorio, acondicionador, mascarilla del pelo? , cacao=bálsamo labial=protector labial, crema solar=protector solar, after sun, "
    "rímel=máscara de pestañas, pintalabios=barra de labios, base de maquillaje=base, corrector, colorete, polvos, sombra de ojos, eyeliner=delineador, brochas=pinceles, "
    "desmaquillante=agua micelar, discos de algodón=algodones, bastoncillos=bastoncillos de oídos, lima=lima de uñas, esmalte=pintaúñas, quitaesmalte, tijeras, "
    "gomas del pelo=coleteros, horquillas, pinzas del pelo, laca, gomina=gel fijador, cera=cera para el pelo, espuma para el pelo, secador? , plancha? , "
    "tiritas, ibuprofeno=pastillas=paracetamol, condones=preservativos, anticonceptivos, lentillas=líquido de lentillas, gafas? , gotas para los ojos=colirio, "
    "pañuelos=clínex=kleenex, toallitas, gel hidroalcohólico, jabón, esponja, toalla pequeña? , chanclas? , cuchillas de depilar=depiladora, bandas de cera, "
    "tapones para los oídos=tapones, antifaz, crema de manos, crema de pies, sérum, contorno de ojos, tónico, exfoliante, aceite, after shave=aftershave, "
    "cepillo de dientes eléctrico, cargador, secador, plancha=plancha del pelo, espejo=espejo de mano, rizador de pestañas=rizapestañas, pestañas postizas, pegamento de pestañas, "
    "cortauñas, limas, palito de naranjo, crema antiarrugas, bálsamo, vaselina, talco, pañales? , chupete? ",
 3: "cepillo interdental, irrigador=irrigador dental, raspador de lengua=limpiador de lengua, blanqueador dental, férula? , retenedor=retenedores, protector bucal? , "
    "champú seco, acondicionador sin aclarado, aceite de argán, sérum capilar, protector térmico, cepillo desenredante=Tangle Teezer, peine de púas, rulos, diadema, cinta del pelo, "
    "pasadores, pinza de garra=pinza, scrunchie, gorro de ducha, toalla de pelo? , redecilla? , "
    "prebase=primer, fijador de maquillaje=spray fijador, iluminador, bronceador=polvos bronceadores, contouring, BB cream, CC cream, cushion, esponja de maquillaje=Beauty Blender, "
    "lápiz de ojos, lápiz de cejas, gel de cejas, máscara de cejas, perfilador de labios, gloss=brillo de labios, labial líquido, paleta de sombras, purpurina? , "
    "brocha de colorete, brocha de polvos, pincel de labios, sacapuntas de maquillaje=sacapuntas, "
    "toallitas desmaquillantes, aceite desmaquillante, bálsamo limpiador, jabón facial=limpiador facial, cepillo facial, rodillo de jade? , gua sha? , parches para ojeras=parches de ojos, "
    "mascarilla facial, mascarilla de tela, crema de noche, crema de día, retinol, vitamina C, ácido hialurónico, niacinamida, "
    "pastillero, antihistamínico, Almax=antiácido, Fortasec=antidiarreico, laxante, pastillas para el mareo=Biodramina, Frenadol, Strepsils=caramelos para la garganta, "
    "termómetro? , gasas, esparadrapo, Betadine, agua oxigenada, alcohol, crema antimosquitos=repelente, Aloe vera, Fenistil, crema para las picaduras, "
    "copa menstrual, salvaslip, bragas menstruales? , test de embarazo? , pastilla del día después? , lubricante, "
    "cera depilatoria fría, crema depilatoria, pinzas de depilar, maquinilla eléctrica, recortadora de barba=cortabarbas, aceite de barba, bálsamo de barba, brocha de afeitar, "
    "navaja de afeitar, piedra de alumbre=alumbre, lápiz hemostático",
 4: "kit de costura=costurero de viaje, imperdibles, botones, aguja e hilo, quitapelusas? , quitamanchas, bolsa de plástico=bolsas zip, mini botes=botes de viaje, "
    "dispensador de pastillas, pastillero semanal, tarjeta sanitaria? , cartilla de vacunas? , "
    "secador de viaje, plancha de viaje, rizador de viaje, adaptador de enchufe=adaptador, cable del móvil, "
    "jabón sólido=champú sólido, desodorante sólido, pasta de dientes en pastillas, cepillo de bambú, peine de madera, esponja konjac, piedra pómez, lima de pies, "
    "crema de talones, polvos de talco para pies, plantillas? , tiritas de ampollas=Compeed, apósitos para ampollas, "
    "spray nasal, suero fisiológico=monodosis de suero, lágrimas artificiales, estuche de lentillas, gafas de repuesto? , gafas de sol? , "
    "parches de nicotina? , chicles de nicotina? , preservativos femeninos? , anillo vaginal? , DIU? , diafragma? , "
    "tinte para el pelo? , mechas? , matizador, champú morado=champú violeta, ampollas para el pelo=ampollas, aceite de coco, "
    "barra de color? , stick de contorno, corrector de color=corrector verde, tinte de labios=tinta de labios, manteca de cacao, exfoliante de labios, "
    "uñas postizas=uñas de gel? , pegamento de uñas, top coat, base coat, aceite de cutículas, empujador de cutículas, cortacutículas, alicates de uñas, "
    "pinzas de cejas, plantilla de cejas, maquinilla de cejas, tijeras de cejas, cepillo de cejas, laminado de cejas? ",
 5: "cepillo de dientes de viaje plegable, pasta de dientes de viaje, colutorio en pastillas, raspador de lengua de cobre, hilo dental con cera, cepillo interproximal, "
    "tónico de agua de rosas=agua de rosas, agua termal=Avène? , bruma facial=bruma, aceite de rosa mosqueta=rosa mosqueta, mantequilla de karité=karité, bálsamo de tigre, "
    "parches de acné=parches para granos, crema de pañal=Mitosyl? , pomada antibiótica, árnica en gel=árnica, crema de cortisona, Bepanthol, Halibut? , "
    "kohl, henna? , gel de aloe, mascarilla de arcilla, peeling, exfoliante químico, ácido salicílico, ácido glicólico, benzoyl? , "
    "cepillo de cerdas de jabalí, peine de carey, peine de asta, cepillo de barba, peine de barba, tijeras de bigote, cera de bigote, "
    "jabón de afeitar, cuenco de afeitar, piedra de alumbre de afeitar, maquinilla de seguridad, navaja barbera, suavizador de cuero? , "
    "perfume sólido, roll-on de perfume, atomizador de perfume=atomizador, muestras de perfume=muestras, muestras de crema, "
    "espejo de aumento, pinzas de punta fina, pinzas de inclinación, rizador térmico de pestañas, peine de pestañas, separador de pestañas, "
    "pastillas de carbón activado, sales de rehidratación=suero oral, Primperan? , Buscapina, Omeprazol, Nolotil, Enantyum, Dalsy, Apiretal"
},
})

MANO.update({
"onomatopeya": {
 1: "guau=guau guau, miau, muu, pío pío=pío, quiquiriquí, cuac=cuac cuac, beee=bee=be, croac=croa, tic tac=tic-tac, pum, bum=boom, achís=achús, glu glu=glugluglú, "
    "ring ring=riiing, toc toc, ja ja=jaja=jajaja, zas, plaf, muac=mua, ñam ñam=ñam",
 2: "bang, crash=crac=crack, clic=click, din don=ding dong=din-don, tolón tolón, bip=bip bip=pi pi=pipí, piii, run run=brum brum=brrrum, chof, chas=chas chas, paf, pam, pumba, "
    "plas plas=plas, clap clap, zzz, ronquido? , hip=hipo, buah=buaaa, snif=sniff, ay, uf, puaj=puaj, bah, ejem, psst=pss, chist=chsss=shhh, oooh, ¡oh!=oh, guay? , "
    "oink=oinc, jiiii=iiih=relincho, hiii=jiii, cri cri, zumbido=bzzz=zzzz, sss=sssss, grrr=grr, auuu=auuuu, uuuh=uh uh, cucú=cucú cucú, ulular? , tururú, chucu chucu=chucuchú, "
    "chachachá? , tachán=chan chan=tachín, tarará, lalala, nananá? , taca taca, catapum=cataplum=cataplúm, patapam? , patapum, bum bum, pum pum, tamtam? , "
    "rataplán, tatatatá=ratatatá, piu piu=pew pew, fiu=fiuuu=fiu fiu, ñic=ñic ñic, cric, ñiiic=chirrido, gluglú, plop, blup, splash=chapoteo, chof chof, "
    "cof cof=cof, achú, mmm, hum, glups=gulp, zaca=zaca zaca? , chasquido? , tic=tic tic, toc=toc toc toc, pitido? , zum=zuuum, vroom=vrum",
 3: "frufrú, tintineo? , tilín=tilín tilín, talán talán, dong, gong, clinc=clin=clin clin, ñec=ñec ñec, crujido? , cronch=crunch=crunch crunch, ras ras, rasca rasca, "
    "chirri chirri? , chop, chap=chap chap, chip chap? , plic ploc=plic plic=plic, ploc, tilín tilán, tin, tan, tantarán, chimpún=chimpum, catacrac, tracatrá, "
    "zigzag? , tictac, tictaquear? , runrún, cuchicheo? , bisbiseo? , susurro? , mur mur? , chachachá, chucuchucu, tuut=tuuut=bocina, piii piii, ñiii, "
    "uiuiui=ui ui ui, nino nino=nino-nino, ni-no ni-no, ta-ta-ta, bop, bep, blip, glitch? , bzz, fzzz, fsss, chisss, pffff=pfff=bufido, buf, uff, puf=pfff, "
    "auch=au, ouch, aaargh=argh, aaah, iiiih, eeeh, ¡hala!=hala, ¡ole!=ole, ¡hurra!=hurra, ¡bravo!=bravo, ¡olé!, yupi, hip hip hurra, "
    "jo jo jo=ho ho ho, je je=jeje, ji ji=jiji, jo jo=jojo, ju ju=juju, mua mua, smack, chuic, slurp, ñaca ñaca? , ñaca, crick crack, cric crac, "
    "kikirikí, cocorocó, clo clo=cloc cloc=cacareo, cua cua, mee, meee, beeeh, muuu, guaguá? , guau guau guau, wof=woof, miaaau, ronroneo=rrrr=prrr, "
    "jiiijiii, jijiji, hiiii, ijiii, ñiii (rata)=ñic ñic, uh-uh, uuuuh (lobo), aullido? , chirp, tuit=tuit tuit, pío pío pío, cri-cri, bzzzz (abeja), sssss (serpiente)",
 4: "tolón, tolón tolón (cencerro)=cencerro, din dan, din-dan, dindón, tantán, ton, tin tin, tañido? , tic-tac del reloj, cucú del reloj, clic-clac=clic clac, "
    "zis zas=zis-zas, zas zas, plin=plin plin, plim, pim pam=pim pam pum, pumba pumba, bum bum bum, brum, brrr=brrrr (frío), ñññ, mmmh, ajá, ajajá, uy=uyuyuy, "
    "ups=oops, ¡zasca!=zasca, ¡toma!=toma, chim pum, catapún, pataplán, patatán, tachín tachín, tarantán, chinchín=chin chin, chin pun, "
    "chuchú=chu-chú=chucu-chucu, chacachaca, traca traca, pirulí? , tiroriro, tirurí, larailo? , trolololó? , dabadabadá? , chiribiribín? , "
    "glo glo=gluglú del pavo=glu glu glu, pavo (gluglú), cuchi cuchi? , cuchufleta? , rrrrr (moto), ñeeee=ñeeeeow, fiuuu (caída), cataplás? , "
    "plaf plaf, plof, pluf, chof, chap chap chap, chapotear? , bluf, blop, gorgoteo=gorgor, gluglú del agua, plic plac, drip? , drop? , tic tic (lluvia), "
    "crash boom bang, kaboom=ka-boom, kapow, pow, bam, wham, zap, zzzap, swoosh=fuiish=fiuuush, whoosh, swish, zoom, vrooom, nyoom, "
    "bip bop, beep boop, pip pip, ring, riing, brrr brrr (vibración)=vibración? , din-don (timbre)=timbre, toc toc (puerta)=llamar a la puerta, "
    "achís (estornudo)=estornudo, cof cof (tos)=tos, hip (hipo), buaaa (llanto)=llanto, snif snif=sniff sniff, zzz (sueño)=ronquidos, ñam ñam ñam, glup",
 5: "chiquichaque, chiquichá, cachicán? , cachiporra? , rataplán plan, parapapán, chundarata=chunda chunda=chunda-chunda, chumba chumba? , pachín? , "
    "tururú pitufo? , tralarí? , tralará=tralalá, tralarita? , tiruliru? , chiribín? , chiribitas? , tilín-tolón, tocotó? , cloc, toc-toc-toc, "
    "pspsps=psss psss (para llamar a un gato), mis mis=misi misi=minino? , pitas pitas=pita pita (gallinas), arre=arre burro, so=soo, jo=joo, ¡ea!=ea, "
    "uyyy, ufff, ayyy, ohhh, ahhh, ehhh, ummm, hmmm, mmm hmm, eh, ¿eh?, ¿qué?, puaj puaj, aj=agh=ugh, bleh=blah, bla bla bla=bla bla, chachi? , "
    "pof, puf (desaparecer)=puf, ¡pum! (disparo)=disparo, bang bang, ratatá, ta-ta-ta-ta, fiuuu-bum, ¡zas, en toda la boca!=en toda la boca, "
    "cri cri (silencio incómodo)=grillos, tic tac tic tac, tururú (trompeta), turuuu, tarariro, ¡tachán!, ¡chan chan chaaan!=chan chan chan, "
    "ñic-ñac, ñec-ñec (colchón), cric-crac (puerta), chirrido de puerta, plaf (bofetada)=bofetada, cachete? , zasca (bofetón), "
    "slurp (sorber), sorber? , gulp (tragar), crunch crunch (comer), chomp, munch, ñaka ñaka, yum yum=yummy, mmm qué rico, "
    "kikirikí (inglés: cock-a-doodle-doo)=cock-a-doodle-doo, woof woof, meow, moo, oink oink, quack, ribbit, tweet tweet, baa, neigh, hoot, buzz, hiss"
},
"mueble": {
 1: "sofá, mesa, silla, armario, cama, estantería, cómoda, mesita de noche=mesilla=mesilla de noche, escritorio, sillón, librería, aparador, vitrina, taburete, banco, mueble de la tele",
 2: "butaca, chaise longue=chaiselongue, puf, mecedora, mesa de centro=mesa baja, mesa de comedor, mesa auxiliar, consola, recibidor, zapatero, perchero, galanero, "
    "tocador, coqueta, cabecero, litera, sofá cama, cuna, trona, cambiador, baúl, arcón, buró, secreter, cajonera, archivador, módulo=mueble modular, "
    "alacena, despensa? , mueble bar, botellero, vinoteca? , mueble de baño, espejo? , biombo, revistero, paragüero, mesa camilla, mesa plegable, silla plegable, "
    "tumbona, sillón reclinable=reclinable, sillón orejero=orejero, sofá chester=chester, sofá rinconera=rinconera, diván, otomana, canapé, "
    "somier, colchón, hamaca, toallero, armario empotrado, vestidor, galán de noche, escabel, reposapiés, mesa de escritorio, silla de oficina=silla de escritorio, silla gaming, "
    "estantería de Ikea=Billy=Kallax, Malm, Poäng, Hemnes, Lack, mesa de Ikea=mesa Lack, aparador de comedor, vajillero, mueble de cocina, isla=isla de cocina, "
    "barra=barra de bar? , taburete alto, banqueta, mesa de noche, mesa de estudio, pupitre, atril, cómoda cambiador, armario ropero=ropero",
 3: "chifonier, sinfonier, bargueño, cómoda abombada, aparador vintage, credenza, sideboard, buffet? , trinchero, platero, rinconera, esquinero, "
    "mesa de billar? , mesa de ping-pong? , futbolín? , piano? , mesa de bridge? , mesa velador=velador, mesa de té, mesa nido=mesas nido, mesa extensible, mesa elevable, "
    "escritorio elevable=standing desk, escritorio en L, buró de persiana, secreter de tapa, papelera? , archivador de cajones, carrito=camarera=carrito auxiliar, "
    "camarera, mueble TV, mueble de salón, mueble librería, estantería flotante=balda=baldas, estante, repisa, ménsula? , vitrina de cristal, "
    "sillón de oreja, sillón Luis XV? , sillón Chesterfield, sillón Barcelona=silla Barcelona, silla Wassily, silla Eames=Eames, silla Tulip=Tulip, silla Thonet=Thonet, "
    "silla de director, silla de enea, silla de mimbre, silla de terraza, silla de bar, silla de playa, silla de comedor, silla tapizada, silla giratoria, silla Panton, "
    "sofá de tres plazas, sofá de dos plazas, loveseat, sofá modular, sofá de exterior, sofá Chester, banco de jardín, banco de pie de cama=banqueta de pie de cama, "
    "cama nido, cama canapé, cama abatible, cama con dosel=dosel, cama de matrimonio, cama individual, cama redonda? , futón, tatami? , "
    "cuna de colecho, moisés, parque de bebé=parque, mesa cambiador, mueble de juguetes=juguetero, baúl de juguetes, "
    "aparador de entrada, mueble de recibidor, banco zapatero, perchero de pie, colgador, armario de cocina, alacena de cocina, especiero, "
    "mueble de lavabo, columna de baño, toallero? , espejo con estante, armario de baño, tocador de baño",
 4: "cómoda Luis XVI, consola isabelina, bargueño castellano, arcón castellano, sillón frailero=silla frailera, sillón de frailero, silla de brazos, escaño, "
    "taquillón, aparador castellano, alacena de obra, poyo? , cantarera, aguamanil, palanganero, tocinera? , fresquera, chinero, "
    "mesa de altar? , mesa de refectorio, mesa de tijera, mesa de libro, mesa de alas abatibles, mesa Tulip, mesa de mármol, mesa de cristal, "
    "sillón Egg=Egg chair, Ball chair, Panton chair, Butterfly chair=silla mariposa, silla Acapulco, silla Tolix, silla Wishbone, silla Cesca, silla Emeco? , "
    "LC4=chaise longue Le Corbusier, Lounge chair Eames, Womb chair, Swan chair, Ant chair, Series 7, Barcelona chair, Brno chair, "
    "Togo=sofá Togo, Camaleonda, Ploum? , Kivik, Söderhamn, Friheten, Ektorp, Klippan, Expedit, Ivar, Pax=armario Pax, Alex=cajonera Alex, Micke, Bekant, Linnmon, "
    "Raskog=carrito Raskog, Lack, Tarva, Brimnes, Hemnes, Songesand, Nordli, Kullen, Billy, Kallax, Malm, Poäng, Strandmon, Stefan, Ingolf, Ekedalen, Mammut? , "
    "mesa de mezclas? , atril de partituras, banco de piano, taburete de piano, mesa de dibujo=tablero de dibujo, caballete? , restirador, "
    "cofre, cajón=cajón de madera, palé=palet=mueble de palés, caja de fruta=cajas de fruta, bobina? , "
    "hamaca colgante, columpio de jardín=balancín, sillón colgante, silla huevo colgante, puf gigante, puf pera, cojín de suelo, otomano",
 5: "canterano, contador (mueble)=contador, papelera (mueble antiguo)=papelera de Salamanca, arqueta, arca, arcaz, escritorio de tapa abatible, galería? , "
    "cómoda bombé, cómoda commode, bonheur-du-jour, secrétaire à abattant, vargueño, trastero de cocina? , mesa de costura, costurero, mesa de juego, mesa de ajedrez, "
    "guéridon, mesa nido Luis Felipe? , tresillo, sofá isabelino, confidente (sofá), tête-à-tête, méridienne, récamier, causeuse, bergère, fauteuil, marquesa (sillón), "
    "silla Luis XV, silla Chippendale, silla Sheraton, silla Windsor, silla Shaker, silla Savonarola, silla jamuga=jamuga, silla de tijera, silla curul, trono? , "
    "silla de Gaudí=silla Calvet, banco Gaudí=trencadís? , silla Barcelona de Mies, mesa Saarinen, aparador Ercol? , "
    "mueble rinconero, vitrina rinconera, aparador vitrina, alacena empotrada, armario de luna, armario de tres cuerpos, armario de dos cuerpos, armario ropero de luna, "
    "cama de hierro forjado, cama turca, cama de barco, cama de columnas, cama abatible Murphy=Murphy bed, catre, jergón, petate, tálamo? , "
    "mesa camilla con brasero=brasero? , faldillas? , mesa de despacho de ministro, escritorio Wooton, escritorio partner, escritorio de cilindro, "
    "librería giratoria, librería de abogado, atril de libro, facistol, ambón? , púlpito? , confesionario? , reclinatorio, banco de iglesia, coro? "
},
"tecla": {
 1: "espacio=barra espaciadora, enter=intro, escape=esc, tabulador=tab, bloq mayús=mayúsculas=caps lock, shift=mayús, control=ctrl, alt, borrar=retroceso=backspace, "
    "suprimir=supr=delete, flechas=flecha=flecha arriba, F5, Windows=tecla de Windows, Ñ=ñ, A, letra=letras, números=número",
 2: "Alt Gr=AltGr, comando=cmd=command, opción=option, fn=función, F1, F2, F3, F4, F6, F7, F8, F9, F10, F11, F12, inicio=home, fin=end, re pág=página arriba=page up, "
    "av pág=página abajo=page down, insertar=insert=ins, impr pant=imprimir pantalla=print screen, bloq num=bloq núm=num lock, pausa=pause, bloq despl=scroll lock, "
    "flecha abajo, flecha izquierda, flecha derecha, punto, coma, arroba=@, almohadilla=#, euro=€, dólar=$, porcentaje=%, interrogación=signo de interrogación, exclamación=signo de exclamación, "
    "guion, guion bajo, barra=barra inclinada=/, barra invertida=\\, comillas, apóstrofo, paréntesis, corchete, llave, más=+, menos=-, igual==, asterisco=*, "
    "punto y coma, dos puntos, tilde=acento, diéresis, menor que=<, mayor que=>, Q, W, E, R, T, Y, U, I, O, P, S, D, F, G, H, J, K, L, Z, X, C, V, B, N, M, "
    "1, 2, 3, 4, 5, 6, 7, 8, 9, 0, cero, uno, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, "
    "tecla del piano=teclas blancas=teclas negras, do, re, mi, fa, sol, la, si, "
    "tecla de volumen=subir volumen=bajar volumen=volumen, silencio=mute, brillo, play=reproducir, pausa (multimedia), siguiente canción, menú? , "
    "tecla de encendido=encendido=power, tecla de apagado, botón de inicio? ",
 3: "tecla de menú contextual=menú contextual, tecla Copilot=Copilot, tecla de función, Ctrl+C? , Ctrl+V? , Ctrl+Z? , Ctrl+Alt+Supr=control alt suprimir, Alt+F4, Alt+Tab, "
    "Cmd+Q? , Cmd+Espacio? , Option+Cmd+Esc? , tecla Hyper? , tecla Meta, tecla Super, tecla Compose, tecla muerta, tecla Kana? , "
    "teclado numérico=numpad, intro del teclado numérico, punto decimal, asterisco del numpad, barra del numpad, "
    "tecla de calculadora=igual de la calculadora, AC=borrar todo, C, CE, M+, M-, MR, MC, raíz cuadrada=raíz, porcentaje de la calculadora, más/menos=±, "
    "tecla del ascensor? , tecla del mando=botón del mando? , tecla del móvil=asterisco del teléfono=almohadilla del teléfono, colgar, descolgar, "
    "tecla del acordeón, tecla del órgano, tecla del clave=clavicémbalo, tecla del sintetizador, tecla de la máquina de escribir=máquina de escribir, retorno de carro, "
    "tabulador de la máquina, tecla de mayúsculas de la máquina, cinta? , tecla del cajero=tecla verde=tecla roja=tecla amarilla, aceptar, cancelar, corregir, "
    "tecla de la Game Boy=A y B? , start, select, tecla de la Nintendo=botón A=botón B, gatillo? , "
    "tecla de silencio del portátil, tecla de modo avión, tecla del teclado retroiluminado, tecla de captura, tecla de bloqueo de pantalla, tecla de búsqueda, "
    "tecla de micrófono, tecla de cámara, tecla de emojis=emojis, tecla de dictado, tecla del asistente, tecla de Netflix? , tecla de YouTube? ",
 4: "SysRq=petsis=pet sis, Break, Scroll Lock (bloq despl), Help, Undo, Redo, Again, Cut, Copy, Paste, Find, Props? , Front? , Open? , Stop, "
    "tecla Fn Lock=Fn Lock, tecla Eject=expulsar, tecla de Spotlight? , tecla de Launchpad? , tecla de Misión Control=Mission Control, tecla Globo=globo terráqueo, "
    "F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, teclas macro, tecla G (gaming)? , WASD=W A S D, "
    "ç=c con cedilla, ç, º=ordinal masculino, ª, ¡, ¿, ´, `, ^, ¨, ~=virgulilla, |=barra vertical=pleca, ¬, ·=punto volado, "
    "tecla AltGr+2=arroba (combinación)? , tecla de la letra Ñ, tecla de ç, tecla de tilde muerta, "
    "tecla del pedal? , tecla del bandoneón, tecla del harmonio, tecla del celesta, tecla del xilófono? , tecla de la marimba? , tecla del glockenspiel? , "
    "tecla del telégrafo=manipulador, tecla Morse, tecla del telex, tecla del Enigma=máquina Enigma, tecla de la caja registradora, tecla del datáfono, "
    "tecla del ATM, tecla del microondas=inicio del microondas, tecla del horno, tecla de la lavadora, tecla del ascensor de emergencia=alarma del ascensor",
 5: "tecla Hiragana, tecla Henkan, tecla Muhenkan, tecla Eisu, tecla Hangul, tecla Hanja, tecla Zenkaku, tecla Ro, tecla Yen, "
    "tecla Any? , tecla Lisp? , tecla Space Cadet=Space-cadet, tecla Top, tecla Front, tecla Greek, tecla Rubout, tecla Line Feed=avance de línea, tecla Repeat, "
    "tecla Here is, tecla Who are you, tecla Answerback, tecla Break del teletipo, tecla Clear, tecla Home del Apple II, tecla Open Apple, tecla Solid Apple, "
    "tecla Run/Stop (Commodore)=Run/Stop, tecla Restore, tecla C= (Commodore)=tecla Commodore, tecla Reset, tecla Shift Lock, "
    "tecla Gold (VT100)? , PF1, PF2, PF3, PF4, tecla Do, tecla Find (VT220), tecla Select, tecla Prev Screen, tecla Next Screen, "
    "Cherry MX, switch mecánico, tecla mecánica, keycap, tecla de membrana, tecla de tijera, tecla de chiclet=teclado chiclet, tecla de goma=Spectrum, "
    "tecla de bandoneón, tecla del piano de juguete, tecla del Casio=teclado Casio, tecla del Bontempi, tecla de pianola, tecla del clavicordio, tecla del fortepiano, "
    "tecla subida? , tecla bajada? , tecla de luz del ascensor? , tecla del intercomunicador? "
},
"rio_espana": {
 1: "Ebro, Tajo, Guadalquivir, Duero, Miño, Guadiana, Júcar, Segura, Nervión, Turia, Manzanares, Pisuerga, Llobregat, Sil, Bidasoa, Urumea",
 2: "Genil, Jarama, Henares, Tormes, Esla, Ter, Segre, Cinca, Aragón, Arga, Oria, Deba, Urola, Nalón, Navia, Eo, Sella, Deva, Pas, Besaya, Nansa, Saja, Asón, Ebro (Reinosa)? , "
    "Ulla, Tambre, Lérez, Mandeo, Mero, Eume, Sor, Landro, Masma, Limia=Lima, Támega, Cabe, Bibei, Jalón, Huerva, Gállego, Guadalope, Matarraña, Mijares, Palancia, Serpis, Vinalopó, "
    "Guadalentín, Mundo, Almanzora, Andarax, Guadalhorce, Guadalmedina, Guadiaro, Guadalete, Barbate, Tinto, Odiel, Piedras, Guadalimar, Guadiana Menor, Jándula, Guadiato, Bembézar, "
    "Zújar, Matachel, Gévora, Alagón, Jerte, Tiétar, Alberche, Guadarrama, Algodor, Cuervo? , Cabriel, Gabriel? , Escabas, Guadiela, Tajuña, Lozoya, Eresma, Adaja, Cega, Duratón, Riaza, "
    "Arlanza, Arlanzón, Carrión, Valderaduey, Órbigo, Cea, Tera, Águeda, Huebra, Yeltes, Francia? , Zadorra, Bayas, Ega, Irati, Salazar, Esca, Noguera Pallaresa, Noguera Ribagorzana, "
    "Garona, Fluvià, Muga, Tordera, Besòs, Foix, Francolí, Gaià, Ebro (delta)=Delta del Ebro, Sella (Arriondas)? ",
}
})

MANO.update({
"festival_cosas": {
 1: "escenario=escenarios, música, cantantes=artistas=grupos, barra=barras, cerveza=cervezas, baños=baños químicos=baños portátiles, gente=público, pulsera=pulseras, "
    "tienda de campaña=tiendas de campaña=camping, food trucks=comida, DJ=dj, entradas=entrada, purpurina=glitter, luces, colas",
 2: "zona de acampada=acampada, carpas, escenario principal, altavoces=bafles, pantallas=pantallas gigantes, confeti, fuegos artificiales, humo=máquina de humo, láseres=láser, "
    "seguridad=seguratas=vigilantes, policía? , ambulancia=puesto médico=sanitarios, cruz roja, socorristas? , punto violeta, punto de información, consigna, taquillas, "
    "cargadores=punto de carga=estación de carga, cajeros, token=tokens=fichas=cashless, recarga de la pulsera, merchandising=merch=camisetas, puestos=stands, patrocinadores, "
    "noria, zona VIP=VIP, backstage, camerinos, prensa, fotógrafos, cámaras, influencers, gorros=sombreros=sombreros de paja, gafas de sol, abanicos, riñonera, "
    "botellas de agua=agua, fuentes de agua, crema solar, sombra=zonas de sombra, césped=hierba, polvo, barro, lluvia, calor, sudor, resaca, "
    "vasos reutilizables=vasos, minis=mini? , cubatas=copas, kalimotxo=calimocho, botellón? , pogos=pogo, crowdsurfing, mosh pit=moshpit, "
    "banderas, pancartas, carteles, cartel del festival=line-up=cartel, horarios=app del festival, mapa, pulsera de tela, pase=acreditación, "
    "furgonetas=furgos, coches, parking, lanzaderas=autobuses lanzadera=autobuses=bus, tren, colas para entrar, cacheos=registro, "
    "ropa de festival=look de festival, coronas de flores, botas de agua=katiuskas, chubasqueros, ponchos, sacos de dormir, colchonetas, hinchables, sillas plegables, "
    "bocadillos, pizza, hamburguesas, kebab, perritos=perritos calientes, patatas, nachos, tacos, crepes, churros, helados? , mojitos, cerveza artesana, refrescos",
 3: "Primavera Sound, Mad Cool, BBK Live, Sónar, FIB, Arenal Sound, Medusa, Viña Rock, Resurrection Fest, Low Festival, Dreambeach, Tomavistas, Cala Mijas, Monegros, "
    "Bilbao BBK Live, Rototom, Azkena, Kilomètric? , Cruïlla, Coachella, Glastonbury, Tomorrowland, Lollapalooza, Burning Man, Woodstock, Rock in Rio, Sziget, Ultra, "
    "aseos con cola, papel higiénico (o la falta de él)=papel higiénico, toallitas, gel hidroalcohólico, tapones para los oídos=tapones, auriculares? , "
    "duchas=duchas del camping, piscina=zona de piscina, chill out=zona chill out, hamacas, puffs, sillones, sofás? , columpio gigante? , "
    "atracciones, tirolina, karaoke, silent disco=disco silenciosa, cine al aire libre? , talleres, mercadillo, puestos de ropa, tatuajes temporales=tatuajes, maquilladores, "
    "glitter bar, peluquería, trenzas, purpurina en la cara, pintura de cara, pegatinas, pins, chapas, pulseras de colores, "
    "drones, globos, hinchables gigantes, mascota del festival, logo, arco de entrada=entrada principal, torre de sonido, mesa de mezclas, técnicos de sonido, roadies, "
    "voluntarios, camareros, trabajadores, staff, organizadores, promotores, artistas invitados, cabeza de cartel=cabeza de cartel, teloneros, sesiones=sesión, after=afterparty, "
    "amaneceres=amanecer, atardecer, sesión de madrugada, bises=bis, setlist, coreografías, karaoke colectivo? , himnos, palmas, mecheros? , linternas del móvil=móviles, "
    "parejas=ligues, drogas, condones=preservativos, mecheros, amigos, grupo de amigos, desconocidos, gente disfrazada=disfraces, guiris, extranjeros, familias? , niños? , perros? ",
 4: "pulsera RFID, cashless, recarga, devolución de saldo, monedero del festival, app oficial, mapa interactivo, cobertura (mala)=sin cobertura, wifi gratis, "
    "punto de reciclaje=reciclaje, contenedores, papeleras, basura=suciedad, voluntarios de limpieza, vasos de plástico tirados? , colillas, latas, "
    "botiquín, carpa médica, psicólogos, punto lila=punto morado, protocolo contra agresiones, puntos de hidratación, nebulizadores=difusores de agua, mangueras, ventiladores, "
    "generadores, focos, torres de luz, estructuras=andamios, vallas, pasarelas, foso=foso de fotógrafos, barreras, gradas, palco, plataforma de accesibilidad, intérprete de signos, "
    "casilla de objetos perdidos=objetos perdidos, oficina de prensa, zona de artistas, catering de artistas, autobuses de giras, furgonetas de producción, camiones, "
    "escenario secundario, carpa electrónica, escenario acústico, escenario de bandas emergentes, escenario patrocinado, escenario de Heineken? , escenario de Estrella? , "
    "Mahou, Estrella Galicia, Estrella Damm, Heineken, Red Bull, Jägermeister, Bacardí, Coca-Cola, Vodafone, Orange, Seat, Cupra, "
    "letras gigantes del festival=letrero del festival, fotocol=photocall, zona instagrameable, noria del Mad Cool? , dragón? , hinchable de la cerveza, "
    "maletas, mochilas, neveras, garrafas de agua, hornillo? , bombona? , mesa plegable, toldo, gazebo, piquetas, martillo de las piquetas, linterna, frontal, powerbank, "
    "ponchos de agua, chanclas, botas militares, kimono de festival? , cinta de pelo, bandana, riñonera de lentejuelas, gafas en forma de corazón, sombrero vaquero",
 5: "Sonorama Ribera=Sonorama, Arenal Sound (Burriana)? , Low (Benidorm)? , Granada Sound, Big Sound, Mallorca Live, Interestelar, Atlantic Fest, Portamérica, O Son do Camiño, "
    "Mad Cool (Villaverde)? , Tomavistas (Tierno Galván)? , Noches del Botánico=Botánico, Starlite, Cap Roig, Porta Ferrada, Jazzaldia, Heineken Jazzaldia, Kutxa Kultur, "
    "Dcode, Paraíso, Brunch in the Park? , Sónar de día=Sónar by Day, Sónar de noche=Sónar by Night, Primavera Pro? , Primavera a la Ciutat? , "
    "Aquasella, Riverland? , Ebrovisión, Gigante, Contempopránea, Wos Festival? , Monkey Week, Bime, Bilbao Live? , Kalorama, NOS Alive, Paredes de Coura, Super Bock, "
    "Roskilde, Rock am Ring, Download, Hellfest, Wacken, Electric Daisy Carnival=EDC, Fuji Rock, Summer Sonic, Splendour in the Grass, Oya, Flow, Øya, "
    "torre de DJ, cabina, CDJ, controladora, tocadiscos=platos, sintetizador modular, LED wall=pantalla LED, CO2 (cañones)=cañones de CO2, cañones de confeti, llamas=lanzallamas, "
    "pirotecnia, chispas frías, bengalas, banderas de países, peluches gigantes? , tótems=totems de festival, palos con objetos=tótems, "
    "letrero «I ♥»? , mascota de Tomorrowland? , libro de Tomorrowland? , pasaporte de Tomorrowland? , DreamVille, Mainstage, The Rose Garden? , Atmosphere? "
},
"antes_dormir": {
 1: "lavarse los dientes=cepillarse los dientes=lavarme los dientes, mirar el móvil=móvil=mirar el teléfono, leer=leer un libro, poner la alarma=poner el despertador, "
    "ponerse el pijama=pijama, ducharse=ducha, cenar, ver la tele=ver una serie=ver Netflix=Netflix, ir al baño=mear=hacer pis, apagar la luz, rezar, beber agua, desmaquillarse",
 2: "darse una ducha, quitarse las lentillas=lentillas, echarse crema=crema=rutina de skincare=skincare, quitarse el maquillaje, peinarse, hacerse una trenza=moño, "
    "cerrar la puerta=echar la llave=cerrar con llave, cerrar las persianas=bajar la persiana, cerrar las ventanas, apagar la tele, cargar el móvil=poner el móvil a cargar, "
    "poner el modo avión=modo avión, scroll=hacer scroll, ver TikTok=TikTok, Instagram, ver vídeos=YouTube, escuchar música=música, escuchar un pódcast=pódcast, "
    "meditar, estirar=estiramientos, yoga, escribir en el diario=diario, pensar=pensar en la vida=comerse la cabeza, darle vueltas a todo=rayarse, preocuparse, "
    "dar las buenas noches=buenas noches, dar un beso=besos, abrazar=abrazos, contar un cuento=cuento, leer un cuento, cantar una nana=nana, mimos, "
    "sexo=hacer el amor, masturbarse? , hablar con la pareja=hablar, mandar un mensaje=WhatsApp=whatsappear, llamar a alguien, "
    "tomar un vaso de leche=leche caliente=vaso de leche, tomar una infusión=infusión=manzanilla=tila, tomar melatonina=melatonina, pastilla para dormir=pastillas, "
    "picar algo=comer algo=yogur=galletas, beber=copa, fumar=cigarro, "
    "sacar al perro=pasear al perro, dar de comer al gato, recoger la cocina=fregar=fregar los platos, poner el lavavajillas, tender la ropa, preparar la ropa de mañana=preparar la ropa, "
    "hacer la mochila=preparar la mochila, hacer los deberes=estudiar, repasar, trabajar? , mirar el correo=correo, revisar la agenda=planificar el día, "
    "contar ovejas, respirar hondo=respiraciones, poner una vela? , ruido blanco, poner el ventilador=ventilador, encender el aire=aire acondicionado, calefacción, "
    "poner la manta=taparse, abrazar la almohada=almohada, colocar los cojines, quitar los cojines de la cama, abrir la cama, hacer la cama? , "
    "bostezar, estirarse, darse la vuelta, acurrucarse, cucharita=hacer la cucharita, poner los pies fríos en la pareja? , cerrar los ojos, soñar? ",
 3: "ponerse la férula=férula, ponerse los tapones=tapones, ponerse el antifaz=antifaz, ponerse los calcetines=calcetines, quitarse los calcetines, quitarse el sujetador=sujetador, "
    "quitarse las joyas=quitarse los pendientes=quitarse el anillo, quitarse el reloj, quitarse las gafas, dejar las gafas en la mesilla, "
    "aplicarse sérum=sérum, contorno de ojos, mascarilla=mascarilla facial, cacao en los labios=cacao, crema de manos, aceite de pelo, cepillarse el pelo=cepillar el pelo, "
    "usar hilo dental=hilo dental, enjuague bucal, tomarse la pastilla=pastilla anticonceptiva, tomar la medicación=medicación, ponerse las gotas, "
    "mirar debajo de la cama=mirar si hay monstruos, dejar una luz encendida=lucecita, enchufar la luz quitamiedos, comprobar el gas, comprobar la puerta, "
    "apagar el router? , desconectar el wifi? , silenciar el móvil=silenciar, activar no molestar=no molestar, poner el móvil boca abajo, "
    "jugar al Candy Crush=jugar al móvil, jugar a la consola=jugar, ver un capítulo más=un capítulo más=otro capítulo, ver una peli, ver el telediario, "
    "Wordle=jugar al Wordle, jugar al Sabihondo=Sabihondo, hacer el crucigrama, sudoku, "
    "leer las noticias, mirar el tiempo=ver el tiempo, mirar el saldo=mirar la cuenta, comprar por internet=Amazon, Shein? , Vinted? , Wallapop? , "
    "stalkear=cotillear Instagram, mirar fotos antiguas, mirar memes, mandar memes, mandar audios, responder mensajes, Tinder=ligar, "
    "hablar solo, cantar, llorar=llorar un poco, reír, rezar el padrenuestro=padrenuestro, dar gracias=agradecer, hacer una lista de tareas=lista, "
    "rascar la espalda=masaje, dar un masaje, abrazar el peluche=peluche, dormir con el peluche, darle un beso al gato, apartar al perro de la cama",
 4: "tomarse un ColaCao=ColaCao, una copa de vino=vino, un vaso de agua en la mesilla, dejar el agua preparada, comer un chocolate, comer un plátano, "
    "lavarse la cara=agua en la cara, exfoliarse, retinol, parches de ojos, cinta de la boca=mouth taping, tira nasal=tiras nasales, spray nasal, Vicks=Vicks VapoRub, "
    "ponerse la crema de pies, ponerse calcetines de gel, hidratarse los labios, ponerse el gorro de satén=gorro de seda=funda de almohada de seda, "
    "hacer una trenza para no enredarse, quitarse las horquillas, rulos sin calor, "
    "cerrar el gas, dejar la ropa en la silla=la silla de la ropa, poner la lavadora, programar la cafetera, preparar el desayuno, hacer el tupper=preparar la comida de mañana, "
    "regar las plantas, cerrar la terraza, encender el deshumidificador, apagar las regletas, sacar la basura=bajar la basura, "
    "escribir tres cosas buenas del día? , diario de gratitud=gratitud, journaling, afirmaciones, visualizar, meditación guiada=Calm, Headspace, "
    "escuchar ASMR=ASMR, ruido marrón, sonidos de lluvia=lluvia, sonidos del mar, música para dormir, audiolibro=Audible, podcast para dormir, "
    "contar hacia atrás, respiración 4-7-8, relajación muscular, body scan=escáner corporal, "
    "rascarse, crujirse los dedos, tirarse un pedo=pedos, roncar, hablar en sueños, rechinar los dientes, "
    "pelearse por la manta, pelearse por el lado de la cama, apagar la luz del pasillo, levantarse otra vez a mear, comprobar que la alarma está puesta",
 5: "ponerse la máquina del CPAP=CPAP, ponerse el pulsioxímetro? , medirse la tensión=tensión, glucemia=medirse el azúcar, pincharse la insulina=insulina, "
    "ponerse la crema de la cara de noche, hacer el método coreano=10 pasos? , slugging, aceite facial, gua sha, rodillo facial, "
    "rezar el rosario=rosario, examen de conciencia, leer la Biblia, oración, ángel de la guarda=jesusito de mi vida, cuatro esquinitas tiene mi cama=cuatro esquinitas, "
    "dar cuerda al reloj, mirar las estrellas, abrir la ventana para ventilar, cerrar las contraventanas, echar el pestillo, comprobar a los niños=mirar a los niños, "
    "darle el biberón al bebé=biberón, dar el pecho=dar de mamar, cambiar el pañal=pañal, poner el chupete=chupete, poner el quitamiedos, cantar el pollito pío? , "
    "leer el horóscopo, tarot? , revisar la Bolsa? , revisar criptos? , Duolingo=hacer la lección de Duolingo, BeReal? , "
    "ver el Telediario de La 1? , Telediario 2? , El Hormiguero? , La Revuelta? , Late Motiv? , ver La isla de las tentaciones? , "
    "hacer la maleta, preparar el bolso del gimnasio, imprimir algo, programar el despertador del lavavajillas? , apagar la caldera, encender el radiador, "
    "comer cereales=bol de cereales, tostada, queso, jamón, cuajada, flan, natillas, sobras de la cena, "
    "hacer flexiones=flexiones, abdominales, plancha (ejercicio), sentadillas? , ducha fría? , baño caliente=bañera, baño de pies, "
    "pensar en el ex, revivir un momento vergonzoso de 2014=pensar en cosas vergonzosas, imaginar conversaciones=discutir en la cabeza, imaginar que eres famoso, planear el futuro"
},
"joya_complemento": {
 1: "anillo=anillos, collar, pendientes=pendiente, pulsera, reloj, gafas de sol=gafas, bolso, cinturón, sombrero, gorra, bufanda, pañuelo, broche, colgante, tobillera, "
    "diadema, corbata, piercing",
 2: "gargantilla, cadena=cadena de oro, aros=pendientes de aro, perlas=collar de perlas, alianza=anillo de boda, anillo de compromiso=solitario, sello=anillo de sello, "
    "gemelos, alfiler de corbata=pasador de corbata, pajarita, tirantes, guantes, gorro, boina, pamela, tocado=tocados, fascinator, tiara, corona, "
    "horquilla=horquillas, pinza=pinza del pelo, coletero=goma del pelo=scrunchie, lazo, cinta=cinta del pelo, turbante, bandana, "
    "riñonera, mochila, cartera=billetera=monedero, clutch=cartera de mano, bandolera, tote bag, maletín, llavero, "
    "chal=echarpe=estola, foulard, pashmina, mantilla, mantón=mantón de Manila, peineta, abanico, paraguas, sombrilla? , "
    "tobillera, pulsera de tobillo, anillo de pie=anillo del pie, cadena de cuerpo=body chain, ear cuff, trepador=pendiente trepador, ear cuff, septum=pendiente de septum, "
    "brazalete, esclava, pulsera de cuero, pulsera de hilo, pulsera de la amistad, pulsera Pandora=Pandora, charm=charms, medalla=medalla de la Virgen, cruz=crucifijo, "
    "rosario, escapulario, amuleto, ojo turco, mano de Fátima=jamsa, trébol, herradura? , detente? , "
    "smartwatch=reloj inteligente, pulsera de actividad, AirPods? , funda del móvil? , gafas graduadas, lentillas de colores? , "
    "medias, calcetines, leggings? , calentadores, manguitos, guantes de piel, mitones, orejeras",
 3: "diamante=diamantes, esmeralda, rubí, zafiro, amatista, topacio, aguamarina, turquesa, ópalo, coral, ámbar, azabache, jade, ónix, granate, circonita=circonitas, perla cultivada, "
    "oro=oro blanco=oro rosa, plata, platino, acero, bisutería, joya de fantasía, joyas de la abuela? , "
    "solitario de Tiffany=Tiffany, Cartier=Love de Cartier, Bulgari, Van Cleef=Alhambra de Van Cleef, Tous=oso de Tous, Pandora, Swarovski, Uno de 50, Pdpaola, Rolex, Casio, Swatch, Omega, "
    "Ray-Ban, Hawkers, Oakley, Prada? , Gucci, Louis Vuitton=LV, Chanel=bolso Chanel, Hermès=Birkin=Kelly, Loewe=Puzzle de Loewe, Michael Kors, Bimba y Lola, "
    "camafeo, relicario, guardapelo, medallón, colgante con foto, inicial=collar con inicial, nombre=collar con nombre, collar de cuentas, collar de conchas, gargantilla de terciopelo=choker, "
    "anillo de sello con escudo, anillo de promesa, anillo de graduación, anillo de matrimonio, sortija, tresillo, eternity=anillo eternity, anillo de pureza, "
    "pendientes de botón, pendientes de lágrima, pendientes largos, chandeliers, criollas, aretes, zarcillos, dormilonas, pendientes de perla, pendientes de diamante, "
    "piercing de la nariz=nariz, piercing del ombligo=ombligo, tragus, hélix=helix, conch, daith, industrial, rook, lóbulo, labret, medusa, monroe, ceja=piercing de ceja, lengua=piercing de lengua, pezón=piercing en el pezón, "
    "dilatador=dilataciones, expansor, túnel, plug, "
    "pulsera de pinchos, collar de pinchos, cinturón de tachuelas, cadena de cartera, cadena de gafas=cordón de gafas, sujetagafas, gafas de ver, gafas de pasta, gafas de aviador, "
    "monóculo, quevedos, lupa? , bastón, reloj de bolsillo, leontina, pluma=pluma estilográfica? , pañuelo de bolsillo=pochette, flor en la solapa=boutonnière, "
    "corbata de lazo, corbatín, chalina, ascot, fajín, faja, tirantes, ligas, liguero? , sombrero de copa, chistera, bombín, fedora, panamá=sombrero panamá, canotier, "
    "gorro de lana, gorro de pescador=bucket hat, beanie, txapela, sombrero cordobés, sombrero vaquero, sombrero mexicano=sombrero de charro, gorra de béisbol, visera",
 4: "brazalete de oro, pulsera de eslabones, pulsera rígida, pulsera tennis=pulsera de tenis, pulsera de abalorios, pulsera de cuentas, pulsera de cristales, pulsera con dijes, "
    "anillo de cóctel, anillo toi et moi, anillo de oro rosa, anillo de plata, anillo ajustable, anillo de humor=anillo del humor, anillo de garra, anillo de calavera, anillo de compromiso de Lady Di? , "
    "collar de choker, gargantilla de perlas, collar de hilo, collar de cordón, cadena de eslabones, cadena cubana, cadena forzada, cadena veneciana, cadena de serpiente, "
    "pendientes desparejados, mono pendiente, pendiente único, pendiente de clip, clip=pendiente de clip, pendientes magnéticos, "
    "tobillera de conchas, tobillera de cascabeles, ajorca, brazalete de brazo=brazalete superior, esclava de bebé, medalla de bautizo, pulsera de recién nacido, "
    "broche de mariposa, broche de flor, broche de abeja, broche vintage, imperdible decorativo, pin=pins, chapa=chapas, parche? , "
    "joyas de Swarovski, joyas de Tous, joyas de Majorica=perlas Majorica, Majorica, Carrera y Carrera, Aristocrazy, Suarez, Rabat, Unode50, Agatha Paris, Singularu, "
    "mantilla española, peineta de carey, peina, mantón bordado, abanico de nácar, pericón, castañuelas? , "
    "kufiya, keffiyeh, velo, hiyab? , chador? , kipá, kippah, turbante sij? , fez, sombrero de mariachi, poncho? , "
    "bolso de mano, bolso bandolera, bolso saco=bolso hobo, bolso shopper, bolso bombonera, bolso cubo=bucket bag, bolso baguette, minibolso, bolso de fiesta, sobre=bolso sobre",
 5: "diadema de Cartier? , tiara de la reina Victoria Eugenia, tiara de las Flores de Lis? , tiara rusa, tiara Cartier Halo, corona de los Reyes Católicos, corona imperial, "
    "collar Corazón del Océano=Corazón del Océano, Hope=diamante Hope, Koh-i-Noor, La Peregrina=perla Peregrina, Cullinan, Estrella de África, diamante Regente, "
    "joyas de la Corona, collar de la reina María Antonieta=asunto del collar, Fabergé=huevo Fabergé, "
    "arracadas, perendengues, almendras? , sarta, hilo de perlas, collar de dos vueltas, sautoir, lariat, collar Y, collar babero=bib necklace, collar de declaración=statement necklace, "
    "pendientes de botón de perla Majorica, pendientes charros=botón charro, botón charro, filigrana=filigrana de plata, joya charra, arracadas extremeñas, aderezo, "
    "lazo de Santa Teresa? , cruz de Caravaca, cruz de Santiago, cruz de Malta, cruz celta, cruz copta, ankh=cruz egipcia, ojo de Horus, escarabajo egipcio, "
    "pulsera de Arnés? , cruz de Lorena, lauburu, trisquel, triskel, rosa de los vientos, mano de Fátima de plata, ojo griego=nazar, cuerno=cornicello, higa=azabache contra el mal de ojo, "
    "chupete de plata? , sonajero de plata? , pasador de pañuelo, pasador de corbata de clip, clip de billetes=pinza de billetes, sujetabilletes, tarjetero, pastillero de plata, "
    "petaca, pitillera, boquilla, encendedor Dupont=Dupont, mechero Zippo, cortapuros? , "
    "gafas Cat-Eye=ojo de gato, gafas wayfarer=Wayfarer, gafas clubmaster=Clubmaster, gafas redondas=gafas de John Lennon, gafas de pasta gruesa, gafas sin montura, lentes de contacto? "
},
"estampado": {
 1: "rayas, cuadros, lunares, flores=floral=estampado de flores, leopardo=animal print, cebra, camuflaje=militar, tie dye=tie-dye, pata de gallo, cachemir=paisley, "
    "liso? , geométrico, tartán=escocés, vichy",
 2: "cuadros vichy=gingham, cuadros escoceses, príncipe de Gales, rombos=argyle, espiga=espiguilla, raya diplomática=diplomática, raya marinera=marinero=rayas marineras, "
    "serpiente=piel de serpiente, tigre, vaca, jirafa, cocodrilo, dálmata, estampado tropical=tropical, hojas=hojas de palmera, frutas=limones=cerezas=fresas, "
    "corazones, estrellas, calaveras, mariposas, pájaros, peces? , anclas, flamencos, unicornios? , dinosaurios, gatos, perros, "
    "étnico=estampado étnico=africano=wax=ankara, azteca=navajo, tribal, mandala=mandalas, batik, ikat, shibori, damasco=damasco floral, toile de Jouy, "
    "psicodélico, op art=óptico, pop art, abstracto, acuarela, degradado=ombré, galáctico=galaxia, mármol, sicodélico? , retro, años 70, vintage, "
    "letras=tipográfico, logotipos=monograma=logomanía=Louis Vuitton, cómic, emojis? , pixel=pixelado, "
    "estampado de mamá=estampado de abuela? , manteles de cuadros, cuadros de picnic, mantel de cuadros rojos, sábanas de flores, colcha de patchwork=patchwork, "
    "lentejuelas? , bordado? , encaje? , punto? , cuadros de leñador=cuadros de franela, cuadros Burberry=Burberry, Missoni=zigzag, zigzag, chevron, espiga, "
    "jacquard, fil coupé? , plumeti, grecas, cenefa? , arabesco, tribal maorí? , huellas=huellas de perro, nubes, arcoíris",
 3: "pied de poule, pata de gallo grande, houndstooth, glen check, tattersall, madras, buffalo check=cuadro búfalo, windowpane=ventana, cuadros galeses, cuadros pequeños, "
    "raya ancha, raya fina, raya bayadera=bayadera, raya de tiza, raya cruzada, raya en diagonal, rayas verticales, rayas horizontales, multicolor=rayas multicolor, "
    "lunares grandes, lunares pequeños, topos=topitos, puntos, confeti, terrazo, salpicaduras=splatter, manchas, "
    "flores pequeñas=liberty, Liberty, flores grandes, florecitas, rosas, margaritas, girasoles, hibiscos, orquídeas, flores secas, botánico, herbario, "
    "leopardo rosa, leopardo de nieve, guepardo, ocelote, piel de vaca, piel de pitón=pitón, pez=escamas, plumas, pavo real, "
    "camuflaje digital, camuflaje desértico, camuflaje de nieve, camuflaje rosa, "
    "geometrías=formas geométricas, triángulos, hexágonos, círculos, cuadrados, cubos=cubos 3D, laberinto, cuadrícula, celosía, trébol=marroquí=estampado marroquí, azulejo=azulejos, "
    "talavera, cerámica=azulejo portugués=azulejos portugueses, mosaico, hidráulico=baldosa hidráulica, art déco, art nouveau=modernista, barroco, rococó, Versace=greca Versace, "
    "cachemira, paisley persa, kilim, alfombra persa, suzani, kente, mudcloth=bogolan, adinkra, kuba, "
    "cuadros de Pucci=Pucci, Marimekko=Unikko, Desigual, Custo=estampado de Custo, Missoni, Emilio Pucci, Dolce & Gabbana=mayólica, Liberty London, Laura Ashley, Cath Kidston",
 4: "toile, chinoiserie, japonés=estampado japonés, seigaiha=olas japonesas, asanoha, sashiko, kikko, shippo, kimono, sakura=flores de cerezo, grullas, koi, "
    "folclórico=folk, tirolés, escandinavo=nórdico, jacquard nórdico=fair isle, Fair Isle, Aran? , copos de nieve, renos, jerséis de Navidad=navideño, "
    "estampado de Halloween, calabazas, fantasmas, murciélagos, esqueletos, "
    "hawaiano=camisa hawaiana, aloha, tiki, palmeras, piñas, sandías, limones sicilianos, naranjas, aguacates, "
    "marinero=náutico, anclas y timones, barcos, cuerdas, conchas, olas, sirenas, "
    "galaxia=espacial, planetas, cohetes, constelaciones, lunas, soles, "
    "infantil, coches, trenes, aviones, ositos, conejitos, nubes y estrellas, globos, piruletas, chuches, "
    "kitsch, animalario, selva=jungla, safari, cebra arcoíris, tigre de Kenzo=Kenzo, Gucci GG=GG, Dior Oblique=Oblique, Fendi FF=FF, Goyard, Burberry Nova Check=Nova Check, "
    "escamas de sirena=sirena, holográfico, tornasolado, iridiscente, glitter, metalizado, foil, reflectante, neón, flúor, "
    "pinceladas, brochazos, garabatos, doodle, dibujado a mano, collage, fotográfico, pixel art, 8 bits, glitch, código QR? ",
 5: "pata de gallo Chanel? , tweed, bouclé, príncipe de Gales Glen Urquhart=Glen Urquhart, tartán Royal Stewart=Royal Stewart, Black Watch, Dress Gordon, Burberry Check, "
    "tartán de clan, cuadro Pendleton, cuadro Prince of Wales, cuadro escocés Barbour=Barbour, raya Breton=marinière, raya Saint James, "
    "Liberty Betsy, Liberty Wiltshire, Liberty Capel, William Morris=Morris, Strawberry Thief, Toile de Jouy pastoral, Indienne, Provenzal=estampado provenzal, "
    "Marimekko Unikko, Orla Kiely? , Pucci Vivara? , Missoni zigzag, Versace Barocco, Hermès carré=pañuelo Hermès, Dior Toile de Jouy, Valentino VLTN? , "
    "khadi? , bandhani, leheriya, kalamkari, block print=estampado de bloque, ajrak, sanganeri, dabu, "
    "aboriginal dot painting=puntos aborígenes, maorí kowhaiwhai, tapa (Polinesia), tapa cloth, kuba cloth, Kente de Ghana, wax holandés, Vlisco, "
    "estampado Memphis=Memphis, Bauhaus, Op Art de Vasarely=Vasarely, Riley=Bridget Riley, Mondrian=estampado Mondrian, Escher=teselación, teselaciones, Penrose, "
    "moiré, guilloché, paisley turco, boteh, buta, cashmere de Cachemira, medallón persa, arabesco andalusí, lacería mudéjar, alicatado, sebka, ataurique"
},
"material_oficina": {
 1: "boli=bolígrafo, lápiz, goma=goma de borrar, grapadora, grapas, clip=clips, post-it=pósit=notas adhesivas, folios=papel, carpeta, archivador, tijeras, celo=cinta adhesiva, "
    "pegamento, típex=corrector, subrayador=fosforito, rotulador, calculadora, agenda, cuaderno=libreta, sacapuntas",
 2: "perforadora=taladradora, quitagrapas, chinchetas, regla, pegamento de barra=Pritt, cola blanca, cinta de embalar=precinto, sobres, sellos, tampón, sello=sello de caucho, "
    "pizarra, rotulador de pizarra, borrador, tablón de corcho=corcho, imanes, portaminas, minas, estuche, portalápices=cubilete, bandeja=bandeja de documentos, "
    "funda de plástico=fundas, separadores, carpeta de anillas, carpeta de gomas, carpeta colgante, dosier, clasificador, archivador AZ, sobre acolchado, "
    "folios de colores, cartulina, papel cuadriculado, bloc de notas, libreta de espiral, cuaderno de tapas duras, Moleskine, agenda de anillas, calendario de mesa=calendario, "
    "ordenador, teclado, ratón, alfombrilla, monitor, impresora, tóner, cartucho, escáner, fotocopiadora, plastificadora, destructora de papel=trituradora, "
    "teléfono, auriculares, webcam, cable, USB=pendrive=memoria USB, disco duro externo, regleta, flexo=lámpara, silla de oficina, escritorio, mesa, "
    "cúter, abrecartas, sacagrapas? , pinza de papel=pinza=pinzas sujetapapeles, gomas elásticas=gomas, etiquetas, etiquetadora, rotulador permanente, marcador, "
    "lápices de colores, ceras? , compás, escuadra, cartabón, transportador, plantilla, tinta, pluma=estilográfica, recambios, borrador de tinta",
 3: "grapadora de brazo largo, grapadora eléctrica, grapadora de tenaza, encuadernadora, canutillo, espiral, tapas de encuadernar, guillotina, cizalla, "
    "taladro de papel=taladradora de papel, perforadora de cuatro agujeros, punteros láser=puntero, presentador inalámbrico, proyector, pantalla de proyección, rotafolio=papelógrafo, "
    "papelera, papelera de reciclaje, contenedor de papel, triturador, máquina de café=cafetera, fuente de agua, nevera? , microondas? , "
    "taco de notas, cubo de notas, banderitas=marcapáginas adhesivos=index, marcapáginas, señalizadores, cinta correctora, corrector líquido, borrador de bolígrafo, goma de tinta, "
    "rotulador fluorescente, Stabilo=Stabilo Boss, Bic=bolígrafo Bic, Pilot=Pilot V5, Frixion=boli borrable, bolígrafo de cuatro colores, Pentel, Staedtler, Faber-Castell, Edding, Sharpie, "
    "Post-it Super Sticky? , Pritt Stick=Pritt, Imedio? , Loctite? , Super Glue=pegamento instantáneo, Tesa? , Scotch? , Milan=goma Milan, Maped, Leitz, Exacompta? , Oxford, Miquelrius, Lamela, "
    "sellos de fecha=fechador, numerador, almohadilla de tinta, tinta para sellos, lacre=sello de lacre, timbre? , "
    "portadocumentos, maletín, carpeta de proyectos, subcarpetas, carpeta de cartón, carpeta de plástico, carpeta con broche=sobre con broche, sobre de burbujas, "
    "etiquetas adhesivas, pegatinas, cinta métrica? , metro? , cinta washi=washi tape, cinta de doble cara, velcro adhesivo, masilla adhesiva=Blu Tack, "
    "pizarra blanca, pizarra de cristal, pizarra de tiza, tizas=tiza, borrador de pizarra, imanes de pizarra, tablero de anuncios, planificador semanal, calendario de pared",
 4: "agenda de Mr. Wonderful=Mr. Wonderful, planner, bullet journal, libreta punteada, papel milimetrado, papel pautado, papel continuo, papel de calco, papel carbón=papel de calco azul, "
    "papel kraft, papel reciclado, papel A3=A3, A4, A5, folios A4, cartulina A3, papel fotográfico, papel adhesivo, etiquetas de impresora, sobres americanos, sobres C5, sobres con ventana, "
    "bolígrafo de gel, bolígrafo retráctil, bolígrafo de punta fina, rotulador de punta fina=fineliner, rotulador de punta pincel=brush pen, rotulador Posca=Posca, marcador de tiza, "
    "lápiz HB, lápiz 2B, lápiz de grafito, lápiz bicolor=lápiz rojo y azul, lápiz de carpintero, lápiz táctil=stylus, lápiz digital, "
    "portaminas de 0,5, minas de 0,7? , goma Milan 430, goma de nata, goma moldeable, goma eléctrica, "
    "almohadilla para muñeca, reposapiés, soporte de portátil, elevador de monitor, organizador de cables=organizador, bandeja de escritorio, organizador de cajones, "
    "lámpara de escritorio, flexo LED, ventilador de mesa? , calefactor? , planta de oficina? , "
    "llave USB, lector de tarjetas, hub USB, adaptador HDMI=HDMI, cable USB-C, cargador del portátil, ratón vertical, teclado ergonómico, auriculares con micro, "
    "agenda telefónica? , tarjetero de visitas=tarjetas de visita, rolodex? , fax? , máquina de escribir? , dictáfono? , sello de goma personalizado",
 5: "pisapapeles, abrecartas de plata, tintero, papel secante=secante, plumín, plumilla, cartucho de tinta de pluma, convertidor de pluma, "
    "Montblanc, Parker, Waterman, Lamy, Pelikan, Sheaffer, Cross, Inoxcrom, Caran d'Ache, Kaweco, Pilot Metropolitan, Rotring=Rotring Isograph, estilógrafo, "
    "grapas 24/6=grapas del 24/6? , grapas 26/6? , grapas 10? , clips mariposa, clips de colores, pinzas mariposa=pinzas de presión, encuadernadores=encuadernadores de latón, "
    "fasteners, anillas metálicas, tornillos de encuadernar, ojales, ojaladora? , remachadora, "
    "carpeta de fuelle, acordeón=carpeta acordeón, archivo definitivo, caja de archivo, archivador de palanca, archivador de cajones, archivador colgante, uñero? , "
    "lomo=etiquetas de lomo, tarjetero de mesa, portanombres=identificador, acreditación, cordón de acreditación=lanyard, tarjeta de fichar, fichero, "
    "papel de seda, papel cebolla, papel vegetal, papel japonés? , papel prensa? , papel couché, cartón pluma, foam=goma eva, "
    "guillotina de palanca, cizalla de rodillo, cúter de seguridad, cuchilla de repuesto, alfombrilla de corte, regla de acero, escalímetro, plantilla de curvas, curvígrafo"
},
})

MANO.update({
"apellido_vasco": {
 1: "Etxeberria=Echeverría=Etcheverría=Echeberría, Aguirre=Agirre, Goikoetxea=Goicoechea, Urrutia, Zubizarreta, Arrizabalaga, Garmendia, Mendizabal=Mendizábal, Iturriaga, "
    "Elizondo, Olaizola, Larrañaga, Uriarte, Zabala=Zabala, Etxebarria=Echevarría=Echebarría",
 2: "Arana, Ibarra, Arteaga, Urquijo=Urkijo, Zuloaga, Zabaleta, Jáuregui=Jauregi, Arregui=Arregi, Iriarte, Ugarte, Arrieta, Mendieta, Aranguren, Garay=Garai, Loyola=Loiola, "
    "Ochoa=Otxoa, Ibarguren, Arrese, Aranzabal, Azkarate=Azcárate, Basterretxea=Basterrechea, Beristain, Elorza, Elorriaga, Elkoro=Elcoro, Errasti, Esnaola, Etxegarai=Echegaray, "
    "Gabilondo, Galarraga, Gaztelumendi, Goñi, Goenaga, Gorostiaga, Gorospe, Ibarrola, Igartua, Iraola, Iribar, Irigoyen=Irigoien, Isasi, Iturbe, Iturralde, Izaguirre=Izagirre, "
    "Jaúregui, Lasa, Lasarte, Lekue=Lecue, Lizarazu, Lizarraga, Lopetegui=Lopetegi, Madariaga, Markaida=Marcaida, Mendiola, Mujika=Mújica=Mugica, Murua, Odriozola, Olabarrieta, "
    "Olano, Olazabal=Olazábal, Ondarra, Oronoz, Otegi=Otegui, Oyarzabal=Oiartzabal, Ozaeta, Salaberria, Sarasola, Txurruka=Churruca, Ubeda? , Unanue, Urdangarin, Uribe, Urkiola, "
    "Urrestarazu, Urtasun, Zabalza, Zaldua, Zamakona, Zarraga, Zubiaurre, Zubieta, Zubillaga, Zulaika, Zurutuza, Zabaleta, Arzak, Berasategui, Subijana, Arguiñano, Aduriz, Atxa",
 3: "Aldekoa, Altuna, Amezaga, Amorrortu, Anduaga, Aramburu=Aranburu, Arambarri, Aranda? , Aranzadi, Arbeloa, Arizmendi, Arruabarrena, Arteche=Artetxe, Askasibar, Astigarraga, "
    "Atutxa, Azpilikueta=Azpilicueta, Azpiroz, Azurmendi, Bengoetxea=Bengoechea, Berasaluce, Bilbao, Burgoa, Elejalde, Elgezabal, Elorduy, Erkiaga, Ezkurra, Gabiria, Galdos, Gallastegi, "
    "Garaikoetxea=Garaicoechea, Garitano, Gaztañaga, Goiburu, Gorostidi, Guridi, Ibaibarriaga, Idigoras, Inchausti=Intxausti, Ipiña, Iriondo, Irureta, Iturrioz, Izeta, Juaristi, "
    "Lacunza=Lakuntza, Landa, Larrinaga, Lasagabaster, Legarreta, Lertxundi, Letamendia, Lizaso, Loinaz, Manterola, Mendibil, Mendoza? , Muguerza, Narbarte, Oñaederra, Ormaetxea, "
    "Orbegozo, Otaño, Otxandiano, Ormazabal, Pagola, Salazar? , Sagastizabal, Sasiain, Soraluze, Telleria, Txapartegi, Ugalde, Uranga, Urdiain, Urigoitia, Urkullu, Urquiza, "
    "Usandizaga, Zabalegui, Zalakain, Zarate=Zárate, Zubiri, Zuazo, Zumalakarregi=Zumalacárregui, Zumeta, Zurbano, Ibarretxe, Ardanza, Garaikoetxea, Imaz, Ortuzar, Esteban? , "
    "Kortabarria, Korta, Errazkin, Izagirre, Etxeita, Aurtenetxe, Iraizoz, Agirretxe, Gorosabel, Zarandona, Urtiaga, Aiestaran, Martínez de Pisón? , Lasa, Olano, Zamora? ",
 4: "Agirrezabala, Agirrebeitia, Aizpurua, Alberdi, Albisu, Alkorta, Altzibar, Amenabar=Amenábar, Amilibia, Anabitarte, Aranberri, Arandia, Aretxabaleta, Argiñano, Aristegi, Arrasate, "
    "Arratibel, Arrillaga, Arrizubieta, Artola, Arzuaga, Ayerza, Azkue, Bakaikoa, Barandiaran, Barrenetxea, Berriozabal, Bidegain, Bizkarra, Egaña, Egibar, Eizagirre, Elustondo, "
    "Erdozain, Eskisabel, Esnal, Etxabe, Etxaniz, Etxenike=Echenique, Etxezarreta, Ezeiza, Gabikagogeaskoa, Galdeano, Gamboa, Gantxegi, Garagorri, Garmendia, Goikoetxea, Gorriti, "
    "Ibarguchi, Igeregi, Insausti, Irazusta, Iriarte, Iturain, Iturrospe, Jauregizar, Labaka, Lafuente? , Lakarra, Landeta, Larrazabal, Larrea, Lazkano, Legorburu, Leturia, Loidi, "
    "Lukiantxuki? , Madinabeitia, Mendibe, Mondragón, Mugarza, Nazabal, Olaetxea, Olasagasti, Olea, Orbe, Orella, Oteiza, Otamendi, Otazua, Pagalday, Saizar, Sarriegi, Sorozabal, "
    "Txakartegi, Ulazia, Unzueta, Urbieta, Urdanpilleta, Uria, Urizar, Urkizu, Urrutikoetxea, Ustarroz, Uzkudun, Yarza, Zabalo, Zalduondo, Zamarripa, Zelaia, Zestau, Zubeldia, Zulueta",
 5: "Aranbarri, Arrospide, Askarraga, Bengoa, Elgoibar, Enbeita, Erauskin, Ergoien, Etxaburu, Gaminde, Goikolea, Gondra, Gorrotxategi, Ibarbia, Igartzabal, Iparragirre, Iraeta, "
    "Isasmendi, Itxaso, Iturbide, Jaio, Lekuona, Lizartza, Loiarte, Mendikute, Mendinueta, Muxika, Oiarbide, Oiartzun, Olaso, Ormaiztegi, Otxoa de Eribe, Sagarna, Sagarzazu, "
    "Txintxurreta, Ubera, Uranzu, Urberuaga, Urdampilleta, Urkia, Usabiaga, Zaldibar, Zarautz? , Zigorraga, Zuaznabar, Zubiaga, Zubikarai, Zuriarrain, Bidaurreta, Arbizu",
}
})

MANO.update({
"personaje_calvo": {
 1: "Homer Simpson=Homer, Mr. Proper=Don Limpio, Lex Luthor, Voldemort, Krilin, Charlie Brown, Gru, Shrek? , Pocoyó? , Calimero? , Tío Fétido=Fétido, Yoda? , Doctor Malito=Dr. Maligno, "
    "Profesor X=Charles Xavier=Xavier, Mortadelo, Aang? , Saitama, Walter White=Heisenberg, Vin Diesel? ",
 2: "Pato Donald? , Señor Burns=Montgomery Burns, Bob Esponja? , Charlie Brown, Caillou, Mr. Magoo=Míster Magoo, Elmer Gruñón? , Popeye? , Tío Gilito? , Patricio? , "
    "Hitman=Agente 47, Kratos, Thanos, Ego=Marvin Ego? , Drax, Nebula, Ancestral=La Anciana=The Ancient One, Kingpin=Wilson Fisk, Doctor Manhattan, Mr. Satán? , Ten Shin Han=Tenshinhan, "
    "Freezer=Frieza? , Monje Shaolin? , Avatar Aang=Aang, Tío Iroh? , Jean-Luc Picard=Picard, Mr. Bean? , Krang? , Doctor Robotnik=Robotnik=Eggman=Dr. Eggman, Wario? , "
    "Ralph Wiggum? , Barney Gumble? , Abuelo Simpson=Abraham Simpson=Abe, Moe Szyslak=Moe? , Apu? , Profesor Frink? , Phineas? , Doctor Doofenshmirtz? , Mike Wazowski=Mike, "
    "Sid el perezoso? , Fester Addams=Tío Lucas=tío Fétido, Uncle Fester, Pinhead=Cabeza de alfiler=Hellraiser, Nosferatu=Conde Orlok, Gollum, Dobby, Kreacher=Kreacher, "
    "Señor Patata=Mr. Potato, Bebé Jefazo? , Stewie Griffin? , Peter Griffin? , Jimmy Neutrón? , Tintín? , Obélix? , Astérix? , Panorámix? , "
    "Filemón, el Súper=Superintendente Vicente, Rompetechos, Bacterio=Profesor Bacterio, Anacleto? , Zipi? , Zape? , Carpanta, Don Pantuflo Zapatilla=Don Pantuflo, "
    "Jean Valjean? , Kojak, Telly Savalas? , Michael Jordan? , Dwayne Johnson? , The Rock? , Jason Statham? , Bruce Willis? , Ben Kingsley? , Pep Guardiola? , Zidane? , Ronaldo? , "
    "Furious? , Pinocho? , Charlie de Charlie y la fábrica de chocolate? , Abuelo Joe? , Daddy Warbucks=Papá Warbucks, Annie (Papá Warbucks), Mr. Clean, "
    "Calvo de la lotería=el calvo de la lotería, Clint Eastwood? , el Profesor de La casa de papel? , Nairobi? , Tokio? ",
 3: "Iroh? , Jinora? , Tenzin, Bumi, Monje Gyatso, Krillin=Krilin, Nappa, Tenshinhan=Ten Shin Han, Chaoz? , Maestro Roshi=Muten Roshi=Tortuga Duende, Monk? , "
    "Saitama de One Punch Man=One Punch Man, Genos? , Silver Fang? , Kuririn=Krilin, Nappa de Dragon Ball=Nappa, Freezer (forma final)=Freezer, Cell? , Majin Buu=Buu, "
    "Doctor Gero? , Kaioh=Kaiosama=Rey Kai, Vegeta? , Tío Phil? , Steve Urkel? , Carlton? , "
    "Señor Miyagi? , Sonny Corleone? , Michael Corleone? , Tony Soprano? , Hank Schrader, Gustavo Fring? , Mike Ehrmantraut=Mike, Lord Voldemort, Quirrell? , Kingsley Shacklebolt=Kingsley, "
    "Ojoloco Moody? , Peter Pettigrew? , Doctor Strange? , Ego? , Doctor Evil=Doctor Malito, Number 2? , Austin Powers? , Mini Me=Mini-Yo, Mini-Yo, "
    "Ernst Stavro Blofeld=Blofeld, Odd Job? , Jaws=Tiburón? , Le Chiffre? , Raoul Silva? , Doctor No? , Hugo Drax? , Max Zorin? , "
    "Jean-Luc Picard (Star Trek), Ilia (Star Trek)=Ilia, Lieutenant Uhura? , Data? , Worf? , Vulcano? , Khan? , Morpheus=Morfeo, Agente Smith? , Neo? , "
    "Furiosa=Imperator Furiosa, Ripley (Alien 3)=Ripley, Eleven (Stranger Things)=Once=Eleven, Matilda? , Charlotte (Sexo en Nueva York)? , "
    "Ben Grimm=La Cosa=Cosa, Silver Surfer=Estela Plateada, Kingpin, Professor X (X-Men), Marrow? , Nebulosa=Nebula, Drax el Destructor=Drax, Okoye, Dora Milaje, "
    "Calvin? , Hobbes? , Garfield (Jon)? , Charlie Brown (Carlitos)=Carlitos, Linus? , Snoopy? , Lucy? , Peppermint Patty? , Franklin? , "
    "Tío Fester, Gomez? , Lurch=Largo, Cosa (Addams)? , Pericles? , Mr. Krabs? , Plankton? , Squidward=Calamardo, Calamardo, Patricio Estrella=Patricio, "
    "Stan Smith? , Hank Hill? , Bobby Hill? , Peggy? , Cleveland? , Quagmire? , Joe Swanson? , Mort Goldman=Mort, Herbert? , Hermes Conrad? , Profesor Farnsworth=Farnsworth, Zapp Brannigan? , Kif? , "
    "Ricky Gervais (David Brent)? , Michael Scott? , Stanley? , Kevin? , Oscar? , Creed? , Andy? , Dwight? , "
    "Mr. Freeze, Hugo Strange, Darkseid, Yoda, Shrek, Brainiac, Lex Luthor (DC), Martian Manhunter=Detective Marciano, Doctor Manhattan (Watchmen)",
 4: "Mr. Proper (anuncio)=anuncio de Mr. Proper, el calvo de Mr. Proper, el abuelo de Heidi? , el señor Rossi? , Barbapapá? , Pocoyó (sin pelo)=Pocoyó, Bebé de Pixar? , Tin Toy=Billy, "
    "Wall-E? , Baymax? , Vladimir Harkonnen=Barón Harkonnen, Paul Atreides? , Thufir Hawat? , Feyd-Rautha, Rabban, Gurney Halleck? , "
    "Thanos (Infinity War), Ronan el Acusador=Ronan, Ego el planeta viviente? , Kang? , Supremo? , Mandarin? , Ultron? , Visión=Vision, Hawkeye? , "
    "Monje Ancestral, Kaecilius? , Wong? , Mordo? , Sentry? , Red Skull=Cráneo Rojo, Cráneo Rojo, Doctor Zola=Arnim Zola, Kingpin (Daredevil), Bullseye? , "
    "Gargamel, Azrael? , Papá Pitufo? , Pitufo Gruñón? , el Mago de Oz? , Rumpelstiltskin? , Jafar? , Hades, Dr. Facilier? , Ratigan? , Mr. Incredible (de mayor)=Mr. Increíble, Bob Parr, "
    "Edna Moda? , Síndrome? , Frozono=Frozone, Gru (Mi villano favorito), el Dr. Nefario=Nefario, Vector? , El Macho? , Mike Wazowski (Monstruos)=Mike Wazowski, Waternoose? , Henry J. Waternoose, "
    "Carl Fredricksen? , Russell? , Muntz? , Remy? , Skinner (Ratatouille)? , Anton Ego, Sid (Toy Story)? , Stinky Pete=Pete el Apestoso, Al McWhiggin=Al, "
    "Bob Esponja (Calamardo)=Calamardo Tentáculos, Plancton? , Larry la langosta? , Arenita? , Gary? , "
    "Homer (Los Simpson), Krusty (calvo debajo de la peluca)=Krusty, Señor Burns (Monty Burns), Ned Flanders? , Lenny? , Carl? , Jefe Wiggum? , Hans Topo=Hans Moleman, Kirk Van Houten? , "
    "Alf? , Gizmo? , E.T.=ET, Golum (El señor de los anillos)=Gollum, Smeagol=Sméagol, Saruman? , Azog=Azog el Profanador, Bolgo? , Thrandruil? , "
    "Lord Farquaad? , Rumpel? , Pinocho? , el Hada Madrina? , Merlín? , Mr. Bean (Rowan Atkinson)=Mr. Bean, Rowan Atkinson? , Patrick Stewart, Telly Savalas, Yul Brynner, Kojak (Telly Savalas)",
 5: "Moby Dick? , Ishmael? , Capitán Ahab? , Nemo (Capitán)? , Gandhi (película)=Gandhi, Kurtz=Coronel Kurtz=Apocalypse Now, Marlon Brando? , Lex Luthor de Gene Hackman? , Lex Luthor de Jesse Eisenberg, "
    "Agente 47 de Hitman, Lucius Malfoy? , el Ancestral de Doctor Strange, Ayla? , Pai Mei, Gogo Yubari? , O-Ren Ishii? , Bill? , Hattori Hanzo? , "
    "Mortadelo (sin disfraz), Filemón (dos pelos)=Filemón Pi, el Súper (Mortadelo y Filemón)=Superintendente, Ofelia? , Bacterio (Profesor Bacterio), Rompetechos (calvo y miope), "
    "Carpanta (Escobar), Don Pantuflo Zapatilla (Zipi y Zape), Doña Jaimita? , Petra? , Don Óptimo? , Anacleto agente secreto? , Pafman? , Superlópez? , "
    "Tío Vázquez? , La familia Ulises? , Doña Urraca? , el Doctor Cataplasma? , Gaspar (el mayordomo)? , "
    "Caníbal Lecter? , Hannibal Lecter? , Buffalo Bill? , Pinhead (Hellraiser), Freddy Krueger? , Uncle Fester (La familia Addams), Gomez Addams? , "
    "Lord Voldemort (sin nariz), Nagini? , Varys=Lord Varys=la Araña, Theon Greyjoy? , el Gorrión Supremo? , Qyburn? , Tyrion? , Bronn? , Davos? , "
    "Jean-Luc Picard (Patrick Stewart), Pazuzu? , Regan? , el Hombre Lobo? , Pennywise? , Nosferatu (Max Schreck), Conde Orlok, Count Orlok, el Hombre Invisible? , "
    "Sinead O'Connor? , Natalie Portman (V de Vendetta)=Evey, Evey Hammond, Charlize Theron (Mad Max)=Furiosa, Sigourney Weaver (Alien 3), Demi Moore (La teniente O'Neil)=La teniente O'Neil, "
    "Britney Spears (2007)? , Jada Pinkett? , Cersei? , Daenerys? , Brienne? , Arya? "
},
"palabra_compuesta": {
 1: "sacacorchos, abrelatas, paraguas, cumpleaños, rascacielos, guardaespaldas, parabrisas, cortaúñas, salvavidas, pasatiempo=pasatiempos, pasaporte, sacapuntas, lavavajillas, "
    "portaaviones, girasol, bocadillo? , mediodía, medianoche, telaraña, pelirrojo, agridulce, sordomudo, limpiaparabrisas, tocadiscos, parachoques, quitamanchas",
 2: "abrebotellas, cascanueces, cortacésped, lanzallamas, matamoscas, mondadientes, pasamontañas, pararrayos, portamonedas, portafolios, quitanieves, rompecabezas, "
    "sacamuelas, salvamanteles, tragaperras, trotamundos, vaivén, malhumor, malpensado, bienvenida, bienestar, hazmerreír, correveidile, sabelotodo, metomentodo, "
    "nomeolvides, ciempiés, milhojas, mapamundi, hispanohablante, angloparlante, altavoz, bocacalle, carricoche, coliflor, aguanieve, aguardiente, aguamarina, "
    "balompié, baloncesto, balonmano, maniatar, manirroto, cabizbajo, boquiabierto, ojiplático, pelilargo, cejijunto, pasodoble, puntapié, sobremesa, sobrenombre, "
    "contraataque, contraseña, contrarreloj, cortafuegos, cortocircuito, cuentagotas, cuentakilómetros, cubrecama, espantapájaros, guardabarros, guardarropa, guardabosques, "
    "hincapié, lanzacohetes, lavaplatos, limpiabotas, montacargas, pisapapeles, portalápices, portarretratos, posavasos, quitaesmalte, rompeolas, sacacuartos, saltamontes, "
    "tapacubos, tirachinas, trabalenguas, tragaluz, vaivén, bajamar, pleamar, Nochebuena, Nochevieja, enhorabuena, madreselva, padrenuestro, avemaría, altibajo=altibajos, "
    "arcoíris, astronave, autopista, autoestop, autobús? , teleférico? , videojuego, fotomatón, motosierra, ferrocarril, radiotaxi, bicicleta? , ",
 3: "abrecartas, aguafiestas, buscapersonas, buscavidas, cagaprisas, calientapiés, catavinos, chupatintas, cortapisas, cubrebotones? , cuentacuentos, descorchador? , "
    "escarbadientes, espantasuegras, friegaplatos, ganapán, girasol, guardacostas, guardagujas, lameculos, lavacoches, limpiacristales, malcriado, malqueda, mandamás, matasanos, "
    "matarratas, matasuegras, metepatas, mondaorejas? , parasol, parapente, paracaídas, pararrayos, pasacalles, pasapurés, pasodoble, pelagatos, perdonavidas, picapleitos, "
    "pintalabios, portaequipajes, portavoz, quitasol, rapapolvo, rascatripas, rompehielos, sacabocados, salpicadero? , saltimbanqui, sinvergüenza, sinsabor, sinfín, "
    "tapabocas, tentempié, tiovivo, todoterreno, tocadiscos, tragasables, trincapiñones? , vagabundo? , vanagloria, veintiún=veintiuno, veintidós, dieciséis, diecisiete, dieciocho, diecinueve, "
    "veintitrés, compraventa, claroscuro, sordociego, agridulce, rojiblanco, blanquiazul, verdiblanco, azulgrana, rojinegro, albiceleste, blanquinegro, "
    "físico-químico? , hispanoamericano, iberoamericano, francoalemán, afroamericano, grecorromano, judeocristiano, latinoamericano, norteamericano, sudamericano, centroamericano, "
    "bocamanga, bocatería? , hojalata, hidroavión? , aguacero? , altiplano, altamar, bajorrelieve, buenaventura, camposanto, caradura, carilargo, casatienda, coliflor, "
    "drogodependiente, electrodoméstico, fotocopia, guardiacivil=guardia civil? , hierbabuena, mediocampista, medioambiente, pelirrojo, pisotón? , quehacer, sobrecoger? , "
    "sordomudo, telenovela, teletrabajo, telebasura, tragicomedia, vaivén, Valdepeñas? , viceversa, vosotros? , nosotros? ",
}
})

MANO.update({
"barrio_bcn": {
 1: "Gràcia=Gracia=Vila de Gràcia, Eixample=Ensanche, el Raval=Raval, el Born=Born, Barceloneta=la Barceloneta, Poblenou=Poble Nou, Sants, Sarrià=Sarria, Barri Gòtic=Gòtic=Gótico=Barrio Gótico, "
    "Les Corts, Sant Andreu, Pedralbes, Horta, el Clot=Clot, Poble-sec=Poble Sec=Pueblo Seco, Sant Antoni=San Antonio, Ciutat Vella",
 2: "Sant Gervasi=San Gervasio, la Bonanova=Bonanova, el Carmel=Carmelo=el Carmelo, Guinardó=el Guinardó, Nou Barris, Sant Martí=San Martín, la Sagrada Família=Sagrada Familia, "
    "Dreta de l'Eixample=Derecha del Ensanche, Esquerra de l'Eixample=Izquierda del Ensanche=l'Esquerra, Fort Pienc, Sant Pere=Sant Pere Santa Caterina i la Ribera=la Ribera=Santa Caterina, "
    "Vila Olímpica=Villa Olímpica, Diagonal Mar, Montjuïc=Montjuic, Tibidabo, Vallcarca, el Putxet=Putxet, Tres Torres=les Tres Torres, Galvany=Sant Gervasi-Galvany, Turó Park=Turó, "
    "la Salut, el Coll, Hostafrancs, la Bordeta, la Marina=Marina, Zona Franca, la Verneda, la Sagrera=Sagrera, el Bon Pastor=Bon Pastor, Navas, Trinitat=Trinitat Vella=Trinitat Nova, "
    "Torre Baró, Ciutat Meridiana, Roquetes=les Roquetes, Verdun, Prosperitat, la Guineueta, Canyelles, Porta, Vilapicina, Horta-Guinardó, Sarrià-Sant Gervasi, Sants-Montjuïc, "
    "Vallvidrera, les Planes, Pedralbes (zona alta)=Zona Alta=zona alta, Maternitat=la Maternitat, Sant Ramon, Badal=Sants-Badal, Font de la Guatlla, Can Baró, la Teixonera, Montbau, "
    "Vall d'Hebron=la Vall d'Hebron, Sant Genís=Sant Genís dels Agudells, la Clota, la Font d'en Fargues, Baix Guinardó, el Camp d'en Grassot=Camp d'en Grassot, Gràcia Nova, "
    "Camp de l'Arpa=el Camp de l'Arpa, Provençals=Provençals del Poblenou, Sant Martí de Provençals, el Besòs=Besòs, el Maresme=Besòs i el Maresme, la Pau, Llacuna=Parc i la Llacuna, "
    "22@=el 22@, Port Olímpic=Puerto Olímpico, Port Vell, Fòrum=el Fòrum, el Congrés=Congrés i els Indians, Baró de Viver, Can Peguera, Turó de la Peira, Torre Llobeta, Vallbona",
 3: "la Marina del Prat Vermell, la Marina de Port, Nova Esquerra de l'Eixample, Antiga Esquerra de l'Eixample, Sant Antoni (mercado)=Mercat de Sant Antoni? , Les Corts (Camp Nou)=Camp Nou, "
    "Pedralbes (monasterio)=Monestir de Pedralbes? , Ciutat Vella (casco antiguo)=casco antiguo, Gòtic (Call)=el Call, la Mercè=barrio de la Mercè? , Santa Maria del Mar? , "
    "Plaça Reial? , La Rambla=las Ramblas=Ramblas, Passeig de Gràcia? , Plaça de Catalunya? , Paral·lel=el Paral·lel=Paralelo, Drassanes? , el Raval (Chino)=barrio Chino=Barrio Chino, "
    "Sant Pau=Sant Pau del Camp? , Hospital de Sant Pau=Recinte Modernista? , Sant Gervasi-la Bonanova, Sarrià (vila)=Sarrià vila, Vallvidrera Tibidabo i les Planes, Collserola, "
    "Can Caralleu, Bellesguard? , Ciutat Diagonal? , Zona Universitària=Zona Universitaria, Diagonal, la Torrassa (L'Hospitalet)? , Sant Ildefons (Cornellà)? , "
    "Poblesec (Blai)=carrer Blai? , Sant Andreu de Palomar=Sant Andreu, Sant Martí (Clot), Bac de Roda? , Glòries=Plaça de les Glòries=Glorias, Encants=els Encants, "
    "el Born (Santa Maria)? , la Ribera (Born)=la Ribera, Santa Caterina (mercado)? , Sant Pere Més Alt? , Llotja? , Barceloneta (playa)=playa de la Barceloneta, "
    "Bogatell, Mar Bella, Nova Icària, Llevant? , Sant Sebastià? , Somorrostro, el Camp de la Bota? , la Mina (Sant Adrià)=la Mina, "
    "Horta (laberinto)=Laberint d'Horta? , Carmel (búnkers)=Búnkers del Carmel=los búnkers, Turó de la Rovira, Park Güell? , Penitents=els Penitents, Vallcarca i els Penitents, "
    "el Farró=Farró, Sant Gervasi de Cassoles, la Bonanova (Sant Gervasi), Muntaner? , Bonanova (plaza)? , Sant Just? , Esplugues? , L'Hospitalet=Hospitalet, Badalona? , "
    "Can Tunis, Port (Zona Franca)=Port, la Vinya? , Can Clos, Polvorí, Bon Pastor (casas baratas)=casas baratas, Trinitat Vella (prisión)? , Ciutat Meridiana (Ciudad sin ley)? ",
},
"se_hace_movil": {
 1: "llamar=llamadas=hablar por teléfono, mandar mensajes=mensajes=whatsapp=whatsappear=escribir, hacer fotos=fotos=sacar fotos, selfies=hacerse un selfie=selfie, "
    "mirar redes sociales=redes=redes sociales=Instagram=TikTok, ver vídeos=vídeos=YouTube, escuchar música=música=Spotify, jugar=juegos=jugar a juegos, mandar audios=audios, videollamadas=videollamada, "
    "buscar en Google=buscar=Google, mirar la hora=la hora, poner la alarma=alarma=despertador, Bizum=hacer un Bizum, pagar=pagar con el móvil",
 2: "grabar vídeos=grabar, hacer scroll=scroll, stalkear=cotillear, ligar=Tinder=apps de citas, leer=leer noticias=noticias, leer libros, mirar el correo=correo=email, "
    "mirar el mapa=Google Maps=GPS=orientarse, pedir un Uber=Uber=Cabify=taxi, pedir comida=Glovo=Just Eat=Uber Eats, comprar=compras=Amazon=Shein, vender=Wallapop=Vinted, "
    "banca online=mirar el banco=banco=app del banco=transferencias, mirar el tiempo=el tiempo, calcular=calculadora, linterna, escanear=escanear un QR=QR, mirar el calendario=calendario=agenda, "
    "notas=apuntar cosas, recordatorios, contar pasos=pasos, cronómetro, temporizador, grabar notas de voz=notas de voz, escuchar pódcast=pódcast=podcasts, escuchar la radio=radio, "
    "ver series=series=Netflix=ver pelis, ver el fútbol=fútbol, directos=Twitch, hacer directos, subir stories=stories=historias, publicar fotos=postear, comentar, dar like=likes, "
    "memes=mandar memes, stickers, emojis, gifs, chatear=chat, Telegram, Discord, Twitter=X, Facebook, LinkedIn, BeReal, Pinterest, Snapchat, "
    "mirar el saldo, recargar el móvil? , pagar el parking, sacar la entrada=entradas, tarjeta de embarque, billete de tren, Renfe, abono transporte, "
    "aprender idiomas=Duolingo, estudiar, hacer deporte=apps de deporte=Strava, meditar, contar calorías, ciclo menstrual=app de la regla, dormir=apps de sueño, "
    "traducir=traductor=Google Translate, leer el horóscopo=horóscopo, Wordle, jugar al Sabihondo=Sabihondo, Candy Crush, Clash Royale, Brawl Stars, Pokémon Go, ajedrez, "
    "editar fotos=filtros, editar vídeos=CapCut, hacer capturas=captura de pantalla=capturas de pantalla=capturas=pantallazo=pantallazos, grabar la pantalla, compartir ubicación=ubicación, "
    "ver porno=porno, sexting, cagar con el móvil=en el váter=mirar el móvil en el baño, perder el tiempo, procrastinar, no hacer nada",
 3: "abrir el coche, controlar la casa=domótica=Alexa, encender las luces, poner la tele=mando de la tele=Chromecast, cámara de seguridad=vigilar, monitor de bebé, "
    "pagar en tiendas=Apple Pay=Google Pay=contactless, sacar dinero, firmar documentos=firma digital, Cl@ve=certificado digital, cita previa=pedir cita, cita del médico, receta electrónica, "
    "tarjeta sanitaria=app de salud, test de alcoholemia? , medir el ruido? , medir distancias=metro, nivel=nivel de burbuja, brújula, linterna, lupa, espejo, "
    "leer código de barras, comparar precios, cupones, tarjeta de fidelidad=Mi Mercadona? , lista de la compra, recetas=cocinar, Thermomix=Cookidoo, "
    "reconocer canciones=Shazam, reconocer plantas=identificar plantas, Google Lens, buscar con la cámara, traducir carteles, "
    "hacer la declaración de la renta=renta, pagar multas, consultar puntos=puntos del carnet, MiDGT=carnet de conducir, DNI digital=MiDNI, "
    "hotspot=compartir datos=compartir internet, router? , conectar al wifi, Bluetooth, AirDrop, mandar archivos, descargar apps, actualizar, "
    "reservar=Booking=Airbnb=ElTenedor=reservar mesa, check-in, alquilar patinete=patinete, alquilar bici=Bicing, compartir coche=BlaBlaCar, "
    "seguir un vuelo=Flightradar, ver el radar de lluvia, buscar piso=Idealista, buscar trabajo=InfoJobs=LinkedIn, Glassdoor? , "
    "apostar=apuestas=casas de apuestas, comprar lotería=lotería, Euromillones, Bolsa=invertir=criptomonedas, Revolut, "
    "rezar=apps de oración? , leer la Biblia? , llamar a emergencias=112, alarma SOS, compartir viaje, Find My=buscar el móvil, "
    "ChatGPT=Claude=hablar con la IA=preguntar a la IA, IA, hacer los deberes, copiar en un examen=chuleta, chuletas",
},
"tiene_hojas": {
 1: "árbol=árboles, libro=libros, lechuga, planta=plantas, cuaderno=libreta, cuchillo, flor=flores, calendario, agenda, periódico=revista, cebolla, pino, repollo=col, espinacas, "
    "sierra, tijeras, rosa, hoja de cálculo=Excel",
 2: "alcachofa, acelgas, endibia, rúcula, canónigos, escarola, perejil, cilantro, albahaca, menta=hierbabuena, laurel, té=hojas de té, tabaco, coca? , marihuana=maría=hierba, "
    "palmera, helecho, pino (agujas)? , roble, haya, castaño, plátano (árbol)=plátano, higuera, parra=vid, olivo, encina, chopo, sauce, abedul, arce, cerezo, naranjo, limonero, "
    "cactus? , aloe vera=aloe, ficus, potos=poto, monstera, hiedra, enredadera, trébol, lirio? , tulipán, girasol, margarita, ortiga, diente de león, "
    "cuchilla=cuchilla de afeitar, navaja, hacha, espada, guillotina, bisturí, cúter, tijera de podar, motosierra, sable, katana, "
    "puerta (hojas de la puerta)=puerta, ventana, armario, biombo, contraventana, persiana? , "
    "libreta de espiral, bloc de notas, diario, álbum=álbum de fotos, carpeta, archivador, folios? , taco de post-it, cómic, tebeo, manga, enciclopedia, diccionario, atlas, Biblia, "
    "mapa? , catálogo, menú? , folleto, guía de teléfonos=páginas amarillas, hoja de reclamaciones, hoja de ruta, currículum=hoja de vida, expediente, informe, "
    "otoño, bosque, selva, jardín, huerto, seto, césped? , ensalada, sándwich? , dolma=hojas de parra rellenas, tamal=hojas de plátano, maki=alga? , "
    "hojaldre=milhojas=masa de hojaldre, cruasán? , palmera de hojaldre, napolitana? , hoja de laurel en el guiso, cocido? ",
 3: "hoja de servicios, hoja de vida, hoja de ruta, hoja de pedido, hoja de reclamaciones, hoja de cálculo de Google=Google Sheets, Word=documento de Word, PDF, web=página web? , "
    "árbol genealógico=árbol de familia, cuaderno de bitácora=bitácora, libro de familia, libro de visitas, libro de reclamaciones, libro de actas, partitura? , "
    "bambú, caña, junco, nenúfar, loto, lavanda, romero, tomillo, orégano, salvia, estragón, eneldo, cebollino, puerro, apio, hinojo, kale=col rizada, col lombarda, coles de Bruselas, "
    "lechuga iceberg, romana, hoja de roble=lechuga hoja de roble, lollo rosso, radicchio=achicoria, berros, espinaca baby, mostaza (hojas), hoja de mostaza, hoja de shiso=shiso, "
    "hoja de parra, hoja de plátano, hoja de bambú, hoja de lima kaffir=kaffir, hoja de curry, hoja de stevia=stevia, hoja de coca, hoja de yerba mate=yerba mate, hoja de tabaco, "
    "hoja de olivo, hoja de laurel, hoja de eucalipto=eucalipto, hoja de higuera, hoja de morera=morera, gusanos de seda? , hoja de arce (bandera de Canadá)=bandera de Canadá, Canadá, "
    "arce japonés, ginkgo, baobab, secuoya, ciprés? , abeto? , acebo, boj, tejo, magnolio, tilo, fresno, olmo, álamo, nogal, almendro, manzano, peral, melocotonero, granado, aguacate, mango, "
    "hoja de sierra, hoja de cuchilla, hoja de bisturí, hoja de cúter, hoja de afeitar, hoja de guillotina, hoja de navaja, hoja de espada, cuchillo jamonero, machete, "
    "ventilador (aspas)? , hélice? , ballesta (muelle)=ballesta, muelle de hojas=suspensión de ballestas, "
    "mesa abatible=mesa de alas, mesa extensible, puerta de dos hojas=puerta doble, ventana de dos hojas, armario de tres hojas, "
    "hoja de oro=pan de oro, hoja de plata, hoja de lata=hojalata, lámina, papel de aluminio? , chapa? , "
    "flor de loto, trébol de cuatro hojas, hoja de cannabis=cannabis, hoja de parra (estatua)? , Adán y Eva=hoja de parra de Adán? "
},
})

MANO.update({
"amarillo": {
 1: "plátano=plátanos=banana, sol=el sol, limón=limones, Pikachu, los Simpson=Simpson=Homer=Bart, pollito=pollo, taxi=taxi de Nueva York, Bob Esponja, girasol=girasoles, "
    "maíz=mazorca, queso, yema=yema de huevo, mostaza, Minions=minion, piña, oro? , canario, patito de goma=pato de goma, autobús escolar",
 2: "submarino amarillo=Yellow Submarine, pimiento amarillo, melón, mango, pomelo, membrillo, calabaza? , patata? , mantequilla, natillas, flan, crema pastelera, paella=arroz amarillo=azafrán, "
    "cúrcuma, curry, Cola Cao? , Fanta de limón, Aquarius? , Sprite? , Kas limón, cerveza? , champán? , "
    "abeja=abejas, avispa, pato=patito, canario, Piolín, Pac-Man=Pacman, Winnie the Pooh=Winnie, Tweety, Garfield? , Pikachu, Psyduck, Mario Kart (Wario)? , Wario, "
    "Big Bird=Paco Pico, SpongeBob, emoji=emojis=carita sonriente, smiley, post-it=pósit, subrayador=fosforito, lápiz HB? , lápiz Staedtler? , "
    "chaleco reflectante=chaleco amarillo, chalecos amarillos, casco de obra=casco, señal de obras, línea continua? , semáforo en ámbar=ámbar=semáforo, tarjeta amarilla, maillot amarillo=Tour de Francia, "
    "Villarreal=Submarino Amarillo, Las Palmas=UD Las Palmas, Cádiz? , selección de Brasil=Brasil, Borussia Dortmund=Dortmund, Renault? , Shell, McDonald's (M amarilla)=McDonald's, Ikea (letras)=Ikea, "
    "DHL, Correos, Ferrari (escudo)? , Lamborghini? , Kodak, Nikon, National Geographic, Snapchat, Chupa Chups=logo de Chupa Chups, Lacasitos? , M&M's amarillo? , "
    "Bob Esponja, Minion, Homer, Bart, Lisa, Maggie, Marge? , Bob Esponja, Pikachu, Kill Bill (Uma Thurman)=Kill Bill, mono amarillo de Kill Bill, Big Bang? , "
    "taxi de Nueva York, autobús escolar americano, Hummer? , Camaro=Bumblebee, Bumblebee, Lamborghini amarillo, Vespa amarilla? , "
    "pollito, polluelo, canario, oriol? , jilguero? , serpiente? , rana dorada, pez cirujano amarillo=Tang, Dory? , Nemo? , "
    "girasol, tulipán amarillo, narciso, diente de león, mimosa, retama, colza=campo de colza, trigo=campos de trigo, paja, heno, "
    "pegamento? , cinta de precaución=cinta amarilla, contenedor amarillo, Mercadona? , Lidl? , Coronita? , Pokémon Amarillo=Pokémon Yellow",
 3: "ictericia, cera de los oídos=cerumen, uñas amarillas, dientes amarillos, orina=pis=pipí, azufre, uranio=yellowcake? , oro, latón, bronce? , ámbar=resina, "
    "topacio, citrino, diamante amarillo, Esmeralda? , cuarzo amarillo, ópalo? , "
    "camiseta del Villarreal, camiseta de Brasil, camiseta del Dortmund, camiseta del Cádiz, camiseta de Las Palmas, camiseta del Barcelona de Guayaquil=Barcelona de Guayaquil, Boca Juniors (franja)=Boca, "
    "maillot amarillo (Tour), jersey de líder? , Lance Armstrong (Livestrong)=pulsera Livestrong, Brasil (Canarinha)=Canarinha, Ucrania (bandera)=bandera de Ucrania, Suecia (cruz)=bandera de Suecia, "
    "bandera de España (franja)=bandera de España, Colombia (bandera)=bandera de Colombia, Venezuela? , Ecuador? , Jamaica? , Alemania? , Bélgica? , Rumanía? , "
    "Ana Botella? , Cristina Cifuentes? , Ciudadanos (naranja)? , lazo amarillo, Cataluña (lazo amarillo)? , Podemos (morado)? , "
    "Bumblebee (Transformers), Pac-Man, Pikachu, Wario, Bowser? , Princesa Daisy=Daisy, Peach? , Kirby? , Tails? , Super Sonic=Súper Sayayin=Super Saiyan, Goku Súper Saiyan, "
    "Bella (vestido amarillo)=Bella de La Bella y la Bestia, Blancanieves (falda amarilla)=Blancanieves, Rapunzel (pelo)? , Winnie, Piolín, Woodstock, Snoopy? , Garfield, "
    "Tweety, Pato Lucas? , Correcaminos? , Speedy González? , Pikachu, Psyduck, Jolteon, Raichu, Zapdos, Meowth? , Electabuzz, Abra, Kadabra, Alakazam, Sandshrew, "
    "Minions, Bob (Minion), Kevin (Minion), Stuart (Minion), Big Bird, Paco Pico, el pájaro de Twitter? , Snapchat (fantasma), "
    "Lemon Pie? , tarta de limón, lemon curd, sorbete de limón, limonada, piña colada, mojito? , margarita? , gin tonic? , cava, sidra, "
    "pan de maíz=pan de maíz, polenta, tortilla de patatas=tortilla, huevo frito, huevos revueltos, omelette, palomitas=palomitas de maíz, patatas fritas, Doritos? , Cheetos? , gusanitos, "
    "queso manchego, queso cheddar=cheddar, queso emmental, queso gouda, mostaza de Dijon, alioli? , mahonesa=mayonesa, curry amarillo, cúrcuma, azafrán, pimentón? ",
 4: "flor de calabaza, flor de calabacín, retama de olor, jara? , hiniesta, tojo, aulaga, árnica, caléndula, crisantemo amarillo, rosa amarilla, margarita amarilla, "
    "canario de Gran Canaria? , jilguero, verderón, oropéndola, abejaruco? , herrerillo? , lavandera boyera, canario silvestre, "
    "rana de flecha dorada, serpiente coral? , mamba? , víbora de pestañas, pez globo? , pez mariposa, pez payaso? , pez cirujano, "
    "submarino de los Beatles, Yellow (Coldplay)=Yellow, Mellow Yellow, Yellow Submarine, Amarillo (J Balvin)? , Amarillo (canción)? , "
    "Yellowstone, río Amarillo=Huang He, mar Amarillo, Amarillo (Texas)? , Zinc? , cadmio (amarillo de cadmio)=amarillo cadmio, ocre, siena? , "
    "La casa amarilla (Van Gogh)=La casa amarilla, Los girasoles=Los girasoles de Van Gogh, El Cristo amarillo, Lichtenstein? , Andy Warhol (plátano)=plátano de Warhol, "
    "chubasquero amarillo, katiuskas amarillas, impermeable de pescador, botas de agua amarillas, IT (Georgie)=Georgie, Paddington (chubasquero)? , "
    "Chupa Chups (Dalí), Mr. Wonderful? , Sabadell (azul)? , Ikea, Hertz, DHL, Cabify? , Glovo, Uber Eats? , Just Eat? , Ryanair? , Vueling, Pringles? , Lay's, Ruffles? , "
    "Correos (bocina), buzón de Correos, cabina telefónica? , tren de Renfe? , taxi de Barcelona? , taxi de Madrid? , ambulancia? , grúa, máquina de obra=excavadora, JCB, Caterpillar, "
    "Nikon, Kodak (película), Post-it 3M, Stabilo Boss, cinta americana amarilla? , Tour de Francia, Nos vemos en el Tour? "
},
"tipo_pan": {
 1: "pan de molde=molde, baguette, barra=barra de pan, chapata=ciabatta, pan integral=integral, pan de centeno=centeno, pan bimbo=Bimbo, pan de payés=payés, hogaza, "
    "pan de pita=pita, pan de hamburguesa=bollo de hamburguesa, pan de perrito=pan de perrito caliente, mollete, pan rallado, pan tostado=tostada=tostadas, picos=picos de pan, colines",
 2: "pistola, bollo=bollos, panecillo=panecillos, barra de cuarto, viena=pan de Viena, pan de leche, brioche, croissant? , pan candeal=candeal, pan de pueblo, pan gallego, pan de Cea, "
    "pan de Alfacar, pan de Teleras=telera, pan de Antequera? , regañá=regañás, pan de cristal, pan de masa madre=masa madre, pan sin gluten=sin gluten, pan de espelta=espelta, pan de avena=avena, "
    "pan de maíz=broa, pan de semillas=pan con semillas=semillas, pan multicereales=multicereales, pan de nueces=nueces, pan de pasas=pasas, pan de aceitunas=aceitunas, pan de cebolla, pan de ajo, pan de queso=pão de queijo, "
    "pan naan=naan, pan árabe=pan de pita, tortilla=tortilla de trigo=tortillas mexicanas, arepa, chapati, roti, lavash, focaccia, grissini, bagel, pretzel=brezel, "
    "pan de Viena, pan de payés, pan de horno de leña=pan de leña, pan blanco, pan negro=pan de centeno negro, pan de soda, pan de muerto, roscón? , panettone, pan dulce, "
    "pan de hot dog, pan brioche de hamburguesa, pan de kebab, pan de sándwich, pan de molde sin corteza, pan de molde integral, pan de cereales, pan rústico, "
    "pan de cuarto, pan de medio, chusco, pan duro, pan sobado, pan bregado, pan lechuguino, pan de Écija? , rosca=rosca de pan, trenza=pan trenzado, "
    "pan francés, baguette francesa, pan alemán, pan de Pagès? , coca=coca de recapte? , pan con tomate=pa amb tomàquet? , pan frito=picatostes=costrones, picatostes",
 3: "pan de Valladolid=lechuguino, fabiola? , pan de flama? , pan de cinta? , pan de Zamora=pan de cuatro canteros=cuatro canteros, pan de Ávila? , pan de Aranda? , pan de Tierra de Campos? , "
    "pan de Lugo? , pan de Carballiño? , bolla gallega=bolla, pan de millo=pan de maíz gallego, pan de Neda? , boroña, torta de maíz, pan de escanda=escanda, "
    "pan de Alfafar? , pa de pagès=pan de pagès, pa de Sant Jordi? , coca de Sant Joan? , pan cateto=cateto, pan de Alcalá? , pan de Écija, pan de Utrera, molletes de Antequera, pan de Rute? , "
    "pan de horno moruno, pan de Tafalla? , pan de Lodosa? , pan de Pamplona? , txapata? , opil? , gatzatua? , talo=talos, "
    "pan de carbón activo=pan negro de carbón=pan de carbón, pan de cúrcuma, pan de remolacha, pan de tinta de calamar, pan de calabaza, pan de zanahoria, pan de plátano=banana bread, "
    "pan de kamut=kamut, pan de trigo sarraceno, pan de quinoa, pan de garbanzo, pan keto, pan proteico, pan de molde sin corteza Bimbo, Bimbo Natural? , "
    "pan bao=bao=baozi, mantou, pan chino, pan japonés=shokupan=pan de leche japonés, melonpan, anpan, pan de Hokkaido, "
    "pan pita turco=pide, simit, lahmacun? , pan de Etiopía=injera, injera, pan ácimo=matzá=pan sin levadura, jalá=challah, pan de molde irlandés? , soda bread, "
    "pumpernickel, pan de Graham? , knäckebrot=pan crujiente sueco, Wasa=biscotes=pan tostado sueco, biscotes, crackers, regañás de Sevilla, picos de Jerez, rosquillos=rosquillas de pan, "
    "pan de pueblo de leña, pan de horno, pan del día, pan de ayer, pan precocido, pan congelado, barra congelada, pan de gasolinera, baguette de Mercadona? , "
    "pan para tostar, pan de bocadillo, pan de mollete, mollete de Antequera, montadito, pulga, bocata? , flauta, baguetina, pan de sándwich alargado? ",
 4: "pain de campagne, pain au levain, ficelle, bâtard, boule, fougasse, épi, pain de mie, couronne, tabatière, "
    "rosetta=michetta, pane carasau=pan carasau, pane di Altamura, pane toscano, ciabatta italiana, piadina, panino, schiacciata, taralli, friselle, "
    "Vollkornbrot, Roggenbrot, Bauernbrot, Brötchen, Semmel, Laugenbrot, Stollen? , Kaiser roll=kaiser, "
    "sourdough=masa madre de San Francisco, cornbread, biscuit americano? , English muffin=muffin inglés, crumpet, scone? , bara brith, "
    "pan de yuca? , pan de bono, almojábana, pandebono, cachito? , pan de jamón, pan de leche venezolano? , marraqueta, hallulla, pan amasado, pan de agua, pan sobao, pan francés cubano, "
    "concha=conchas, bolillo, telera mexicana, birote, pan de elote, tortilla de maíz, tlayuda, "
    "pita griega, horiatiko, koulouri, lagana, barbari=pan barbari, sangak, taftoon, khubz, markook, ka'ak, "
    "paratha, puri, bhatura, kulcha, appam, dosa? , idli? , pão francês, broa de milho, pão alentejano, regueifa, bolo do caco, "
    "pan de cerveza, pan de vino, pan de chocolate=pan de cacao, pan de sobrasada? , pan de chorizo=preñao=bollo preñao, bollo preñado, hornazo, empanada? , "
    "torta de aceite=tortas de aceite, torta de Inés Rosales? , torta de gazpacho=torta de gazpacho manchego, torta cenceña, pan de gazpacho, "
    "pan de hamburguesa negro, pan de hamburguesa de colores, pan de hamburguesa de patata=potato bun, pan de perrito de brioche, pan de bao para hamburguesa",
 5: "lavash armenio, matnakash, tandir non=non, lepyoshka, khachapuri, shotis puri, tonis puri, lahoh, malawach, jachnun, kubaneh, "
    "chapati de Kenia, mandazi, kisra, aish baladi, aish shamsi, msemen, batbout, khobz, harcha, krachel, "
    "pain d'épices, kugelhopf=kouglof, pain viennois, pain aux céréales, pain complet, pain de seigle, pain brié, pain de Lodève, pain bouillé, "
    "pan de Cruz? , pan sobao canario? , pan de puño, pan de higo=pan de higos, pan de Calatrava, pan de Cádiz? , pan de Cuenca? , pan de Lorca? , "
    "pan de Alcalá de Guadaíra, pan de Morón? , pan de Écija (bollo), pan de la Bañeza? , pan de Montijo? , pan de Arévalo? , "
    "llonguet, panet, coca de llavaneres? , coca de vidre, coca de forner, coca de crema? , ensaïmada? , quarto? , "
    "pa de pessic? , pa de fetge? , pa amb oli, pa de figa, pa de motlle, pa de barra, pa de quilo, pa de ronyó, pa de xeixa, pa de blat de moro, pa negre, pa de Sant Jordi (sobrasada)"
},
"sopa_crema": {
 1: "gazpacho, salmorejo, sopa de fideos=sopa con fideos, consomé, caldo=caldo de pollo, crema de calabaza, crema de verduras, puré=puré de verduras, sopa de ajo=sopa castellana, "
    "ramen, crema de calabacín, sopa de cebolla, cocido (sopa)=sopa de cocido, sopa de marisco, sopa de tomate, crema de champiñones",
 2: "ajoblanco, porrusalda, sopa de pescado, bullabesa, caldo gallego, sopa de picadillo, sopa de letras, sopa de estrellitas, minestrone, vichyssoise=vichysoise, crema de puerros, "
    "crema de zanahoria, crema de espárragos, crema de guisantes, crema de lentejas, puré de patatas? , crema de marisco, bisque=bisqué=bisque de bogavante, crema de nécoras, "
    "sopa miso=miso, pho, sopa wonton=wonton, sopa agripicante, sopa de tortilla, sopa de pollo, sopa de lentejas, harira, borsch=borscht, gulash? , sopa thai=tom yum, tom kha, "
    "sopa de calabaza, sopa de verduras, sopa juliana, sopa de arroz, sopa de almejas=clam chowder, chowder, sopa de cebolla francesa, sopa de mejillones, sopa de puchero, "
    "sopa de galets=escudella, escudella, caldo de huesos, caldo de verduras, caldo de pescado, fumet, consomé al jerez, sopa de menudillos, sopa de garbanzos, "
    "crema de coliflor, crema de brócoli, crema de espinacas, crema de alcachofas, crema de boletus=crema de setas, crema de castañas, crema de pimientos, crema de remolacha, "
    "crema de queso, crema de aguacate, crema fría, gazpacho de sandía, gazpacho de fresa, salmorejo de remolacha, porra antequerana=porra, pipirrana? , "
    "caldo de cocido, sopa de cocido madrileño, sopa de pan, sopa de almendras, sopa de mariscos, sopa de rape, sopa de merluza, zarzuela? , suquet? , marmitako? , ",
 3: "sopa de ajo con huevo, sopas de ajo, sopa del Cuarto de Hora=sopa de cuarto de hora, sopa de sémola, sopa de tapioca, sopa de maravilla, sopa de pistones, sopa de cabello de ángel, "
    "sopa de pasta, sopa de ternera, sopa de rabo de toro=sopa de rabo, sopa de callos? , sopa de mondongo=mondongo, sopa de lentejas rojas, sopa de alubias, sopa de judías, "
    "gazpachuelo, gazpacho manchego? , gazpacho extremeño, ajo blanco de Málaga, sopa de tomate extremeña, sopa de pescado de Cádiz, caldillo de perro, sopa de galets, "
    "escudella i carn d'olla, caldo canario, puré de patatas, potaje? , sopa de berros, sopa de ortigas, sopa de acelgas, sopa de col, sopa de repollo, sopa de calabacín, "
    "crema de nabo, crema de chirivía, crema de apio, crema de hinojo, crema de puerro y patata, crema de cebolla, crema de ajo, crema de tomate, crema de pimiento asado, "
    "crema de calabaza y jengibre, crema de zanahoria y naranja, crema de lentejas rojas, crema de garbanzos, crema de alubias, crema de maíz, crema de patata, crema de berenjena, "
    "crema de queso Idiazábal, crema de queso azul, crema de gambas, crema de cangrejo, crema de langosta, crema de centollo, crema de cigalas, crema de pescado, "
    "sopa de miso con tofu, sopa de udon=udon, soba, laksa, pho bo, pho ga, sopa de fideos chinos, sopa de wantán, sopa de maíz china, sopa de huevo, egg drop soup, "
    "gumbo, gazpacho andaluz, sopa de tortilla mexicana, pozole, menudo, caldo de res, sancocho, ajiaco, locro, chupe de camarones=chupe, cazuela chilena, sopa paraguaya? , "
    "goulash, solyanka, shchi, ukha, okroshka, avgolemono, fasolada, tarator, ribollita, pappa al pomodoro, stracciatella, zuppa toscana, minestra, "
    "cullen skink, cock-a-leekie, mulligatawny, sopa de guisantes con jamón=sopa de guisantes, erwtensoep, waterzooi, caldo verde, sopa da pedra, açorda, "
    "harira marroquí, chorba, shorba, sopa de lentejas libanesa, mercimek, yayla çorbası, işkembe, tom yum goong, tom kha gai, sopa de coco",
 4: "sopa de arroz con almejas, sopa de mariscos gallega, caldo de Castilla, sopa castellana con huevo escalfado, sopa de truchas, sopa de bacalao, sopa boba=sopa de pan y ajo, "
    "migas? , sopa de sangre? , sopa de cardo, sopa de grelos=caldo de grelos, caldo de unto, caldo de nabizas, caldo de berzas, sopa de berza, pote asturiano? , "
    "porrusalda con bacalao, purrusalda, sopa de pescado donostiarra, zurrukutuna, sopa de ajo vasca, sopa de verduras vasca, "
    "sopa mallorquina=sopes mallorquines, sopa de peix, sopa d'all, sopa de galets i pilotes, sopa de farigola=sopa de tomillo, sopa de Menorca? , "
    "sopa de picadillo jerezana, sopa de tomate de Huelva? , gazpacho de Antequera? , mazamorra? , ajoarriero? , sopa canaria de millo, potaje canario? , rancho canario, "
    "sopa de cebolla gratinada, sopa de cebolla con queso, soupe à l'oignon, velouté, crème Dubarry, crème Crécy, potage Parmentier, crème Saint-Germain, crème Argenteuil, "
    "consomé de ave, consomé de buey, consomé al oporto, consomé con yema, consomé a la reina, consommé julienne, bouillon, court-bouillon, fumet de pescado, dashi, "
    "caldo de pollo con fideos, sopa de pollo de la abuela, sopa de Navidad=sopa de Nochebuena, sopa de almendras de Navidad, sopa de galets de Navidad",
 5: "sopa de cuarto de hora andaluza, sopa de almorta? , sopa de garbanzos con espinacas, sopa de tagarninas, sopa de espárragos trigueros, sopa de setas de cardo, "
    "crema de ortigas, crema de borraja, crema de cardo rojo, crema de alcachofa de Tudela, crema de pimiento del piquillo, crema de calçots, crema de castañas de Galicia, "
    "sopa de ajo de Lalín? , caldo de Lalín? , sopa de fariñas, sopa de ajo cabañil? , sopa de cabra? , sopa de liebre? , sopa de perdiz, sopa de caracoles, "
    "sopa fría de melón, sopa fría de pepino, sopa fría de aguacate, sopa fría de cerezas, sopa fría de remolacha (Lituania)=šaltibarščiai, chlodnik, "
    "bortsch ucraniano, rassolnik, kharcho, hamin? , kubbeh, matzo ball soup=sopa de matzá, cholent? , "
    "bird's nest soup=sopa de nido de golondrina, shark fin soup=sopa de aleta de tiburón, sopa de tortuga, sopa de serpiente, sopa de ginseng=samgyetang, haejangguk, kimchi jjigae, "
    "sopa de lima yucateca, sopa de lima, caldo tlalpeño, caldo de siete mares, menudo rojo, pozole verde, sopa azteca, sopa de fideo mexicana, chilpachole, "
    "mondongo colombiano, mute santandereano, sopa de mondongo puertorriqueña, sopa de mariscos dominicana, sancocho de gallina, sopa de quinua, chairo, fricasé? , "
    "callaloo, pepper pot, groundnut soup, egusi, ogbono, harira de Ramadán, bissara, sopa de lentejas egipcia, molokhia"
},
"arbol": {
 1: "pino, roble, olivo, encina, abeto, palmera, sauce=sauce llorón, chopo=álamo, haya, castaño, cerezo, naranjo, manzano, limonero, almendro, eucalipto, platanero=plátano de sombra=plátano, "
    "ciprés, baobab, secuoya, arce",
 2: "higuera, nogal, avellano, peral, melocotonero, ciruelo, albaricoquero, granado, níspero, mandarino, aguacate=aguacatero, mango? , cocotero, datilera=palmera datilera, olmo, fresno, "
    "abedul, tilo, acacia, magnolio, jacarandá, ginkgo, laurel, madroño, alcornoque, quejigo, rebollo, pino piñonero, pino silvestre, pino carrasco, cedro, tejo, sabina, enebro, "
    "acebo, boj, alerce, castaño de Indias, almez, morera, moral, algarrobo, árbol del amor, ailanto, falsa acacia, árbol de Navidad=abeto de Navidad, bonsái=bonsai, drago, "
    "caoba, ébano, teca, sándalo, bambú? , ceiba, árbol del caucho=hevea, ficus, árbol del pan, árbol de Júpiter? , flamboyán, tabachín, ombú, araucaria, ombú, "
    "sauce blanco, chopo lombardo, álamo blanco, álamo negro, plátano de sombra, falso pimentero, paulownia, catalpa, liquidámbar, arce japonés, arce rojo, ciprés de Leyland, "
    "secuoya gigante, pino canario, palmera canaria, palmera de abanico, washingtonia, árbol de Guernica=Gernikako Arbola, árbol de la vida? , manzano silvestre, serbal",
 3: "pinsapo, abeto rojo, abeto de Douglas, pino negro, pino laricio, pino rodeno=pino resinero=pino marítimo, pino insigne=pino de Monterrey, pino de Alepo, pino canario, "
    "roble albar, roble carballo=carballo, roble americano, roble melojo=melojo, quejigo, alcornoque, coscoja, encina carrasca, haya roja, castaño gallego, abedul blanco, aliso, avellano silvestre, "
    "fresno de hoja estrecha, olmo de montaña, olmo siberiano, tilo de hoja grande, mostajo, serbal de cazadores, arce campestre, arce de Montpellier, acirón, almez, "
    "tejo, acebuche, lentisco? , algarrobo, azufaifo, membrillero, caqui, kaki, chirimoyo, papayo, guayabo, maracuyá? , litchi, mangostán, durián, jaca, carambolo, "
    "nogal americano=pecana, nogal negro, castaño de Indias, castaño dulce, cedro del Líbano, cedro del Atlas, cedro del Himalaya, ciprés común, ciprés de los pantanos, tuya, falso ciprés, "
    "secuoya roja, metasecuoya, wollemia, araucaria chilena=pehuén, pehuén, kauri, eucalipto rojo, eucalipto azul, acacia mimosa=mimosa, jacaranda, tipuana, ceibo, palo borracho, "
    "palmera real, palma de cera, palmito, palmera de Canarias, palmera washingtonia, palmera cocotera, palma de aceite, cocotero, "
    "baobab africano, árbol del dragón=drago, árbol de la seda, árbol del cielo, árbol de las pelucas, árbol del caramelo, árbol del pañuelo, ginkgo biloba, "
    "sauce cabruno, sauce blanco, mimbrera, taray, chopo temblón, álamo temblón, fresno de flor=fresno de maná, olmo común, olmo blanco, morera blanca, morera negra, "
    "laurel de Indias, ficus elástica=ficus, ficus benjamina, higuera de Bengala=baniano, banyan, árbol sagrado bodhi=higuera de las pagodas, mangle, manglar",
 4: "pino de Oregón, pino ponderosa, pino de Weymouth, pino cembro, pino bristlecone, pino longevo=Matusalén (árbol), Matusalén, General Sherman, Hyperion, Árbol de Teneré, "
    "abeto blanco, abeto de Nordmann, picea, picea de Sitka, picea azul, tsuga, alerce europeo, alerce japonés, criptomeria, cunninghamia, sequoiadendron, taxodium, "
    "roble de los Pirineos, roble pubescente, roble rojo, roble de Turquía, quejigo andaluz, encina de Quercus ilex=Quercus ilex, Quercus, Fagus, Pinus, Abies, Olea europaea, "
    "carpe, ojaranzo, avellano de Turquía, castaño de agua? , nogal de Persia, caria, pacana, árbol de Judas=árbol del amor, ciclamor, cercis, gleditsia, robinia, sófora, "
    "albizia=acacia de Constantinopla, árbol de la seda, catalpa, paulownia imperial, tulipero=árbol de los tulipanes, liriodendron, magnolio de flor, magnolia grandiflora, "
    "almez, lodón, aligustre, árbol de la goma, ombú pampeano, ceiba pentandra, kapok, baobab de Madagascar, baobab de Grandidier, árbol botella, palo santo, guayacán, "
    "jacarandá mimosifolia, tabebuia=lapacho, lapacho, ipe, quebracho, algarrobo blanco, caldén, tala, espinillo, palo borracho rosado, "
    "sangre de drago=drago de Socotra, drago milenario=Drago de Icod, Árbol del Tule=árbol del Tule, ahuehuete, sabino, ceiba sagrada, árbol de la vida de Bahréin, "
    "árbol del Teneré, árbol de Guernica (roble), Pino de Formentor, Olivo de Ulldecona? , Castaño de los Cien Caballos, Tejo de Bermiego, Árbol de la Noche Triste, Carballo de Santa Margarida? ",
 5: "Pinus pinea, Pinus sylvestris, Pinus halepensis, Pinus nigra, Pinus pinaster, Pinus canariensis, Abies pinsapo, Quercus robur, Quercus petraea, Quercus pyrenaica, Quercus faginea, Quercus suber, "
    "Fagus sylvatica, Castanea sativa, Betula pendula, Alnus glutinosa, Fraxinus excelsior, Ulmus minor, Tilia platyphyllos, Acer pseudoplatanus, Acer campestre, Sorbus aucuparia, "
    "Taxus baccata, Juniperus thurifera, Ilex aquifolium, Arbutus unedo, Celtis australis, Ceratonia siliqua, Ficus carica, Juglans regia, Corylus avellana, Prunus avium, "
    "Platanus hispanica, Populus nigra, Populus alba, Salix babylonica, Eucalyptus globulus, Eucalyptus camaldulensis, Cupressus sempervirens, Cedrus libani, Ginkgo biloba, "
    "Sequoia sempervirens, Sequoiadendron giganteum, Adansonia digitata, Dracaena draco, Phoenix canariensis, Phoenix dactylifera, Washingtonia filifera, Ceiba speciosa, "
    "árbol de hierro, ironwood, quiebrahacha, palo de rosa, palisandro, wengué, iroko, sapelli, okumé, balsa=árbol de balsa, cedro rojo, cedro de Virginia, "
    "árbol del caucho de Pará, gutapercha, chicle (árbol)=chicozapote, zapote, mamey, nance, jobo, marañón=anacardo, pistachero, almendro amargo, "
    "árbol del té=melaleuca, árbol de cajeput, árbol del incienso=Boswellia, árbol de la mirra, árbol del clavo, canelo, árbol de la nuez moscada, árbol del cacao=cacao, cafeto, árbol de la quina"
},
"animal_granja": {
 1: "vaca=vacas, cerdo=cerdos=chancho, gallina=gallinas, oveja=ovejas, cabra=cabras, caballo=caballos, burro=asno, pato=patos, conejo=conejos, pollo=pollos, gallo, perro, gato, "
    "pavo, toro, cordero, ternero=ternera",
 2: "oca=ganso, pavo real, mula=mulo, yegua, potro, poni=pony, buey, cerdito=lechón=cochinillo, cabrito, chivo, macho cabrío, carnero, codorniz, paloma, palomas, "
    "pintada=gallina de Guinea, faisán, avestruz=granja de avestruces, emú, llama, alpaca, búfalo=búfala, ratón? , rata? , mosca? , abeja=abejas=colmena, gusano de seda, caracol=caracoles, "
    "trucha=piscifactoría, pez? , vaca lechera, toro bravo? , vaca frisona=frisona, cerdo ibérico=ibérico, cerdo vietnamita, oveja merina=merina, oveja latxa=latxa, cabra montés? , "
    "gallo de pelea? , pollito=pollitos, polluelo, patito, ansarón, borrego, cordero lechal, ternerito, novilla, vaquilla, jaca, burra, pollino",
 3: "vaca pirenaica, vaca asturiana, rubia gallega, vaca avileña, vaca retinta, vaca tudanca, betizu, pottoka, caballo cartujano=caballo andaluz=pura raza español, caballo percherón=percherón, "
    "asno zamorano-leonés=burro zamorano, burro catalán, burro andaluz, burro majorero, mulo zamorano, cerdo duroc=duroc, cerdo celta=porco celta, cerdo pietrain, cerdo landrace, large white, "
    "chato murciano, euskal txerria, oveja churra, oveja manchega, oveja carranzana, oveja xalda, oveja rasa aragonesa, cabra murciana, cabra malagueña, cabra florida, cabra payoya, cabra majorera, "
    "gallina castellana negra, gallina utrerana, gallina prat=gallina del Prat, gallina de Mos, euskal oiloa, gallina pedresa, gallina sedosa=sedosa, gallina guineana? , gallina Leghorn, gallina Rhode Island, "
    "pato mulard=mulard, pato de Barbaria, pato Pekín, ganso de Toulouse, ganso del Empordà, pavo negro, pavo bronceado, pavo de Navidad? , "
    "conejo gigante de España, conejo de Nueva Zelanda, cobaya=conejillo de Indias, chinchilla? , hurón, "
    "yak, cebú, bisonte, camello, dromedario, reno, vicuña, guanaco, ciervo=granja de ciervos, gamo, jabalí=granja de jabalíes, "
    "abeja reina, zángano, lombriz=lombrices=lombricultura, grillos=granja de grillos, saltamontes? , cochinilla? , "
    "tilapia, dorada (piscicultura), lubina (piscicultura), rodaballo (piscicultura), mejillón (batea)=mejillones, ostra=ostras, almeja? , "
    "perro pastor=pastor, mastín, perro de presa, gato de granja, gato del granero, perro guardián",
 4: "vaca Angus=Aberdeen Angus, vaca Hereford, vaca charolesa=charolais, vaca limusina=limousin, vaca Wagyu=wagyu, vaca Highland=vaca peluda escocesa, vaca Jersey, vaca Guernsey, vaca suiza parda=parda alpina, "
    "vaca morucha, vaca sayaguesa, vaca berrenda, vaca cachena, vaca caldelá, vaca frieiresa, vaca vianesa, vaca bruna de los Pirineos, vaca menorquina, vaca mallorquina, vaca palmera, "
    "toro de lidia, cabestro, buey de trabajo, "
    "caballo hispano-árabe, caballo árabe, caballo frisón, caballo appaloosa, caballo cuarto de milla, caballo mustang? , caballo losino, caballo de las Retuertas, caballo gallego=garrano, jaca navarra, "
    "burro de Poitou, burro balear, burro de las Encartaciones, burro miniatura, "
    "cerdo Mangalica=mangalica, cerdo Bísaro, cerdo negro canario, cerdo de Guinea? , minipig=cerdo enano, "
    "oveja Suffolk, oveja Texel, oveja Lacaune, oveja Assaf, oveja de Ouessant, oveja Jacob, oveja Valais de nariz negra=oveja de nariz negra, oveja Dorper, oveja segureña, oveja ojinegra, "
    "cabra Angora, cabra cachemira, cabra Saanen, cabra Alpina, cabra Nubia, cabra enana, cabra pigmea, cabra blanca de Rasquera, cabra verata, cabra azpi gorri, "
    "gallina Brahma, gallina Cochinchina, gallina Orpington, gallina Sussex, gallina Wyandotte, gallina Plymouth, gallina araucana=araucana, gallina Marans, gallina Pita Pinta, gallina Sobrarbe, "
    "pato corredor indio=pato corredor, pato Khaki Campbell, pato Rouen, ganso africano, ganso chino, ganso de Embden, pavo Bourbon, pavo de Narragansett, "
    "codorniz japonesa, perdiz roja=perdiz, faisán dorado, pintada de cuello, paloma buchona, paloma mensajera, paloma de raza",
 5: "vaca alistana-sanabresa, vaca serrana negra, vaca mostrenca, vaca pasiega, vaca terreña, vaca sayaguesa, vaca murciana-levantina, vaca marismeña, vaca negra andaluza, vaca canaria, "
    "betizu (vaca salvaje vasca), monchino, ternera gallega, buey de Cádiz? , toro de la Vega? , "
    "caballo marismeño, caballo monchino, caballo de pura raza menorquina, caballo mallorquín, caballo burguete, caballo hispano-bretón, jaca Trotona? , caballo asturcón=asturcón, "
    "cerdo gochu asturcelta=gochu, cerdo ibérico manchado de Jabugo, cerdo lampiño, cerdo torbiscal, cerdo entrepelado, cerdo retinto, cerdo chato vitoriano, "
    "oveja xisqueta, oveja ripollesa, oveja aranesa, oveja ansotana, oveja roya bilbilitana, oveja maellana, oveja montesina, oveja lojeña, oveja palmera, oveja canaria de pelo, "
    "cabra pirenaica, cabra bermeya, cabra guadarrameña, cabra retinta, cabra negra serrana, cabra de las Mesetas, cabra palmera, cabra tinerfeña, cabra moncaína, cabra mallorquina, "
    "gallina penedesenca, gallina empordanesa, gallina andaluza azul, gallina sureña, gallina valenciana de Chulilla, gallina menorquina, gallina eivissenca, gallina extremeña azul, gallina de Morada? , "
    "pato de Marans? , oca de Brecon, oca de Steinbacher, pavo de Norfolk, pavo Royal Palm, "
    "lama vicuña, huarizo, misti, paco-vicuña, dzo, gaur, banteng, búfalo de agua, búfalo murrah, cebú brahman, watusi=vaca watusi, ankole-watusi"
},
"animal_venenoso": {
 1: "serpiente=serpientes=víbora, escorpión=alacrán, araña=arañas, medusa, cobra, viuda negra, abeja, avispa, pez globo, rana venenosa=rana dardo, tarántula, sapo, "
    "mamba negra=mamba, pez escorpión=pez piedra, ornitorrinco",
 2: "víbora áspid=áspid, víbora hocicuda, culebra bastarda? , escolopendra=ciempiés, avispón=avispa asiática=velutina, avispa asiática, abejorro, hormiga roja=hormiga de fuego, oruga procesionaria=procesionaria=oruga, "
    "araña reclusa=reclusa, araña lobo, araña de rincón, araña bananera, araña de embudo, tarántula de Brasil? , escorpión amarillo, escorpión negro, alacrán de corteza, "
    "taipán=taipán del interior, cascabel=serpiente de cascabel, mamba verde, cobra real, cobra escupidora, krait, serpiente coral=coralillo, serpiente marina, víbora del Gabón, víbora de Russell, "
    "boomslang, terciopelo=fer de lance, jararaca, punta de lanza, bushmaster=cascabel muda, mocasín=boca de algodón, "
    "monstruo de Gila, lagarto de cuentas, dragón de Komodo, salamandra=salamandra común, tritón, sapo de caña=sapo marino, rana dorada, "
    "pulpo de anillos azules=pulpo de anillos, avispa de mar=medusa de caja, carabela portuguesa, medusa irukandji=irukandji, anémona=anémonas, coral de fuego, "
    "caracol cono=cono, pez león, pez escorpión, pez piedra, raya=pastinaca=raya látigo, pez araña=araña de mar=faneca brava, escorpina=rascacio, pez sapo, erizo de mar, "
    "musaraña, solenodonte, loris lento=loris perezoso, pitohuí, ornitorrinco (macho), equidna? , "
    "milpiés, garrapata? , mosquito? , chinche? , mosca tse-tsé? , abeja africana=abeja asesina, hormiga bala, avispa tarántula, oruga de fuego=lonomia, oruga gata=oruga peluda",
 3: "víbora de Seoane, víbora europea=víbora común, culebra de Montpellier=culebra bastarda, culebra de cogulla, áspid europeo, víbora cornuda, víbora de arena, víbora del desierto, víbora cornuda del Sáhara, "
    "cerasta, equis=echis=víbora de escamas aserradas, víbora de Malasia, víbora de pestañas, víbora rinoceronte, víbora de Gaboon, cobra de anteojos, cobra egipcia, cobra de Mozambique, cobra de agua, "
    "mamba de Jameson, mamba de Oeste? , taipán costero, serpiente marrón oriental=serpiente parda oriental, serpiente tigre, serpiente de la muerte=death adder, serpiente marina de Belcher, krait anillado, "
    "serpiente de cascabel diamantina, crótalo cornudo, crótalo de Mojave, cabeza de cobre=copperhead, surucucú, cascabel de Aruba, "
    "araña de Sídney=araña de embudo de Sídney, araña errante brasileña=Phoneutria, araña violinista, viuda marrón, viuda roja, araña de espalda roja=redback, araña de seis ojos de la arena=Sicarius, "
    "Latrodectus, Loxosceles, Phoneutria, tarántula goliat, tarántula de rodillas rojas? , "
    "escorpión cazador de la muerte=Leiurus=deathstalker, escorpión de cola gruesa, escorpión emperador, Androctonus, Centruroides, Tityus, Buthus=alacrán común, "
    "escolopendra gigante, escolopendra de Amazonas, avispa mandarina? , avispón gigante asiático=avispón asesino, hormiga saltadora=hormiga toro, hormiga cosechadora, "
    "rana dardo dorada=Phyllobates terribilis, Dendrobates, rana flecha azul, rana tomate, sapo corredor? , sapo partero? , sapo común, salamandra de fuego, tritón de vientre rojo, tritón ibérico, "
    "pez cirujano? , pez conejo, pez globo japonés=fugu, fugu, pez gato venenoso, morena? , pez escorpión de Indo-Pacífico, pez araña común, pez piedra de estuario, "
    "medusa luminiscente=Pelagia noctiluca, aguamala, ortiga de mar=medusa ortiga, Chrysaora, Chironex fleckeri, Physalia, velero? , medusa huevo frito? , "
    "pulpo de anillos azules mayor, sepia flamboyante, cono geográfico=Conus geographus, cono textil, gusano de fuego=gusano de fuego marino, gusano erizo, "
    "pez león rojo, pez escorpión barbudo, raya látigo, raya eléctrica? , tembladera? , anguila eléctrica? , "
    "musaraña de cola corta, solenodonte cubano, solenodonte de La Española, loris perezoso pigmeo, desmán? , pájaro pitohuí encapuchado, ifrita, codorniz venenosa? ",
 4: "Vipera latastei=víbora hocicuda, Vipera seoanei, Vipera aspis, Vipera berus, Macrovipera lebetina, Daboia russelii, Bitis gabonica, Bitis arietans=víbora bufadora, Cerastes cerastes, "
    "Echis carinatus, Naja naja, Naja haje, Naja nigricollis, Ophiophagus hannah, Dendroaspis polylepis, Dendroaspis angusticeps, Oxyuranus microlepidotus, Oxyuranus scutellatus, Pseudonaja textilis, "
    "Notechis scutatus, Acanthophis antarcticus, Hydrophis belcheri, Bungarus caeruleus, Bungarus fasciatus, Micrurus, Calliophis, Crotalus adamanteus, Crotalus atrox, Crotalus horridus, "
    "Agkistrodon contortrix, Agkistrodon piscivorus, Bothrops asper, Bothrops atrox, Bothrops jararaca, Lachesis muta, Dispholidus typus=boomslang, Thelotornis=serpiente de ramas, "
    "Atrax robustus, Hadronyche, Phoneutria nigriventer, Loxosceles reclusa, Loxosceles rufescens, Latrodectus mactans, Latrodectus hasselti, Latrodectus geometricus, Latrodectus tredecimguttatus=viuda negra mediterránea, "
    "Leiurus quinquestriatus, Androctonus australis, Androctonus crassicauda, Centruroides sculpturatus, Tityus serrulatus, Hottentotta, Parabuthus, Buthus occitanus, "
    "Scolopendra gigantea, Scolopendra cingulata, Vespa velutina, Vespa mandarinia, Vespa crabro, Apis mellifera scutellata, Paraponera clavata, Solenopsis invicta, Thaumetopoea pityocampa, Lonomia obliqua, "
    "Phyllobates terribilis, Phyllobates bicolor, Dendrobates tinctorius, Dendrobates azureus, Oophaga pumilio, Rhinella marina, Bufo bufo, Salamandra salamandra, Taricha granulosa, "
    "Takifugu rubripes, Synanceia verrucosa, Pterois volitans, Trachinus draco, Scorpaena, Dasyatis pastinaca, Chironex fleckeri, Carukia barnesi, Physalia physalis, Pelagia noctiluca, "
    "Hapalochlaena lunulata, Metasepia pfefferi, Conus geographus, Conus textile, Hermodice carunculata, Blarina brevicauda, Solenodon paradoxus, Nycticebus, Pitohui dichrous, Ornithorhynchus anatinus",
}
})

MANO["encima_cintura"] = {
 1: "brazo=brazos, mano=manos, pecho=pechos=tetas=senos, cuello, hombro=hombros, espalda, corazón, pulmón=pulmones, estómago=barriga=tripa, dedo=dedos, codo, muñeca, "
    "ombligo, axila=sobaco=axilas, hígado, costillas=costilla, uña=uñas",
 2: "antebrazo, bíceps, tríceps, pulgar=dedo gordo de la mano, índice, corazón (dedo)=dedo corazón=dedo medio, anular, meñique, palma=palma de la mano, nudillo=nudillos, "
    "abdomen=abdominales=abdominal, pezón=pezones, garganta, nuca, clavícula, escápula=omóplato=omoplato, esternón, columna=columna vertebral, vértebras=vértebra, "
    "riñón=riñones, bazo, páncreas, vesícula=vesícula biliar, diafragma, tráquea, esófago, laringe, faringe, nuez=nuez de Adán, tiroides, timo, "
    "pectorales=pectoral, dorsales=dorsal, trapecio, deltoides, oblicuos, lumbares=zona lumbar, torso=tronco, tórax, caja torácica, cintura? , costado, "
    "omóplatos, húmero, cúbito, radio, carpo, metacarpo, falanges, articulación del hombro, muñeca (hueso), venas, arterias, aorta, vena cava, "
    "piel, vello del pecho=pelo del pecho, vello de las axilas, lunar? , pecas? , tatuaje? , areola, glándula mamaria, mamas, escote, canalillo, "
    "corva del brazo=pliegue del codo, sangradura, muñeca (pulso), pulso, riñonada, rabadilla? , boca del estómago, epigastrio, hipocondrio, plexo solar",
 3: "manguito rotador, supraespinoso, infraespinoso, redondo mayor, redondo menor, subescapular, romboides, serrato=serrato anterior, dorsal ancho, pectoral mayor, pectoral menor, "
    "recto abdominal, transverso del abdomen, oblicuo externo, oblicuo interno, intercostales, esternocleidomastoideo, escalenos, braquial, braquiorradial, coracobraquial, "
    "pronador, supinador, flexor, extensor, tenar=eminencia tenar, hipotenar, lumbricales, interóseos, aductor del pulgar, "
    "atlas, axis, vértebras cervicales=cervicales, vértebras dorsales=dorsales=vértebras torácicas, vértebras lumbares, disco intervertebral=disco, médula espinal=médula, apófisis, "
    "acromion, coracoides, glenoides, cabeza del húmero, epicóndilo, epitróclea, olécranon, hueso de la risa=hueso de la alegría=nervio cubital, escafoides, semilunar, piramidal, pisiforme, "
    "trapecio (hueso), trapezoide, grande=hueso grande, ganchoso, metacarpianos, falange proximal, falange media, falange distal, xifoides=apéndice xifoides, manubrio, cartílago costal, costillas flotantes, "
    "aurícula=aurículas, ventrículo=ventrículos, válvula mitral, válvula aórtica, válvula tricúspide, pericardio, miocardio, endocardio, coronarias=arterias coronarias, carótida, yugular, "
    "subclavia, arteria braquial, arteria radial, arteria cubital, vena cefálica, vena basílica, vena cubital, bronquios=bronquio, bronquiolos, alvéolos, pleura, mediastino, "
    "duodeno, píloro, cardias, epiglotis, cuerdas vocales, glotis, paratiroides, glándulas suprarrenales=suprarrenales, uréter? , pelvis renal, "
    "ganglios linfáticos=ganglios, ganglios axilares, conducto torácico, nervio vago, nervio frénico, plexo braquial, nervio radial, nervio mediano, nervio cubital, "
    "túnel carpiano, tabaquera anatómica, palma (líneas)=líneas de la mano=línea de la vida, huella dactilar=huellas dactilares, yema=yemas de los dedos, cutícula, lúnula, "
    "michelines=lorzas, flotador, tableta=tableta de chocolate=six pack, alas de murciélago (brazos)=alas de murciélago, sobaquillo? , papada? , cuello (nuca), cogote, pescuezo",
 4: "intestino delgado (parte alta)? , yeyuno, colon transverso, ángulo hepático, ángulo esplénico, epiplón=omento, peritoneo, mesenterio, vena porta, arteria hepática, tronco celíaco, "
    "conducto colédoco=colédoco, conducto cístico, conducto pancreático, islotes de Langerhans, ampolla de Vater, esfínter de Oddi, cardias gástrico, fundus, antro pilórico, "
    "lóbulo hepático, lóbulo pulmonar, lóbulo superior, lóbulo medio, lóbulo inferior, língula, hilio pulmonar, carina, cartílago tiroides, cartílago cricoides, aritenoides, "
    "nódulo sinusal, nódulo auriculoventricular, haz de His, fibras de Purkinje, cuerdas tendinosas, músculos papilares, tabique interventricular, orejuela, arco aórtico, aorta torácica, aorta abdominal, "
    "vena ácigos, conducto arterioso? , ligamento arterioso, tronco pulmonar, arteria pulmonar, venas pulmonares, "
    "plexo cervical, ganglio estrellado, cadena simpática, nervio intercostal, nervio torácico largo, nervio axilar, nervio musculocutáneo, nervio supraescapular, "
    "ligamento coracoclavicular, ligamento coracoacromial, articulación acromioclavicular, articulación esternoclavicular, articulación glenohumeral, rodete glenoideo, bursa subacromial, "
    "membrana interósea, retináculo flexor, aponeurosis palmar, vaina tendinosa, polea, polea A2, tendón flexor, tendón extensor, capucha extensora, "
    "fascia toracolumbar, cuadrado lumbar, psoas? , erector de la columna=erectores, multífidos, rotadores, semiespinoso, esplenio, elevador de la escápula, "
    "triángulo de auscultación, fosa supraclavicular, fosa infraclavicular, surco deltopectoral, línea alba, línea semilunar, ombligo (cicatriz umbilical), cicatriz umbilical",
 5: "cordones tendinosos=chordae tendineae, cuerdas del corazón, poleas anulares, poleas cruciformes, arteria de Adamkiewicz, arco de Riolan, arcada de Frohse, arcada de Struthers, "
    "triángulo de Calot, triángulo de Koch, canal de Guyon, espacio de Disse, cápsula de Glisson, cápsula de Bowman, asa de Henle, mácula densa, aparato yuxtaglomerular, nefrona, glomérulo, "
    "corpúsculos de Hassall, nódulo de Virchow, punto de Erb, haz de Bachmann, red de Chiari, válvula de Vieussens, tendón de Todaro, fosa oval, limbo de la fosa oval, cresta terminal, "
    "músculos pectíneos, trabéculas carnosas, banda moderadora, ligamento de Struthers, músculo palmar largo, músculo palmar corto, anconeo, músculo esternal, músculo subclavio, "
    "omohioideo, esternohioideo, esternotiroideo, tirohioideo, digástrico, milohioideo, geniohioideo, platisma, largo del cuello, escaleno mínimo, intertransversos, interespinosos, "
    "cisterna del quilo, conducto linfático derecho, ganglios de Rotter, ganglios paraesternales, ganglios mediastínicos, ganglios traqueobronquiales, "
    "glándulas de Montgomery, ligamentos de Cooper, conductos galactóforos, senos galactóforos, cola axilar de Spence, pezón supernumerario, mama supernumeraria, "
    "os acromiale, costilla cervical, costilla lumbar, apófisis odontoides=diente del axis, ligamento transverso del atlas, ligamento alar, ligamento nucal, ligamento amarillo, "
    "anillo fibroso, núcleo pulposo, foramen intervertebral, conducto vertebral, cono medular, intumescencia cervical, astas anteriores, sustancia gris, sustancia blanca, "
    "mesotelio, pleura parietal, pleura visceral, receso costodiafragmático, ligamento pulmonar, ligamento falciforme, ligamento redondo del hígado, lóbulo caudado, lóbulo cuadrado, lóbulo de Riedel, "
    "escotadura cardíaca, cisura oblicua, cisura horizontal, lóbulo de la ácigos, segmentos broncopulmonares, acino pulmonar, saco alveolar, poros de Kohn, canales de Lambert"
}

MANO.update({
"planta_interior": {
 1: "potos=poto=pothos, cactus=cactus, aloe vera=aloe, ficus, monstera=costilla de Adán, orquídea, helecho, sansevieria=lengua de suegra=espada de San Jorge, suculenta=suculentas=crasas, "
    "planta del dinero=pilea=planta china del dinero, cinta=cintas=malamadre=planta araña, bonsái, poinsettia=flor de Pascua, kalanchoe, begonia",
 2: "potus, espatifilo=cuna de Moisés=lirio de la paz, zamioculca=zamioculcas=ZZ, calathea, maranta, ficus lyrata=ficus lira, ficus benjamina, ficus elástica=árbol del caucho, "
    "dracena=palo de agua=tronco de Brasil, yuca=yucca, kentia=palmera kentia, areca=palmera areca, palmera de salón=chamaedorea, ave del paraíso=estrelitzia, filodendro=philodendron, "
    "hiedra=hedera, peperomia, crasa? , echeveria, jade=árbol de jade=crassula, haworthia, collar de perlas=senecio, cactus de Navidad=schlumbergera, aloe, lithops=piedras vivas, "
    "anturio, bromelia, guzmania, violeta africana=saintpaulia, ciclamen, azalea? , gardenia, jazmín, hortensia? , orquídea phalaenopsis=phalaenopsis, tillandsia=clavel del aire, "
    "aglaonema, dieffenbachia=difenbaquia, croton, cóleo, fittonia=planta mosaico, hipoestes=planta de las pecas, tradescantia=amor de hombre, oxalis, planta del té? , "
    "albahaca, menta, perejil, romero? , lavanda? , planta carnívora=atrapamoscas=dionea, nepenthes, sarracenia, drosera, "
    "planta de plástico=planta artificial, musgo=terrario, bambú de la suerte=lucky bamboo, alocasia=oreja de elefante, colocasia, strelitzia, schefflera=cheflera, pachira, ficus ginseng",
 3: "calathea orbifolia, calathea lancifolia, calathea zebrina, maranta leuconeura=planta de la oración, stromanthe, ctenanthe, philodendron birkin, philodendron pink princess, "
    "monstera adansonii=monstera monkey, monstera deliciosa, rhaphidophora, epipremnum=pothos dorado, pothos marmolado, scindapsus, syngonium, hoya, hoya kerrii=corazón de hoya, ceropegia=corazones enredados, "
    "begonia maculata=begonia de lunares, begonia rex, peperomia sandía=watermelon peperomia, peperomia obtusifolia, pilea peperomioides, pilea cadierei, soleirolia=lágrimas de ángel, "
    "nertera, sedum, sempervivum=siempreviva, aeonium, kalanchoe tubiflora, gasteria, adromischus, euphorbia, cactus de Pascua, mammillaria, opuntia=chumbera? , echinopsis, cereus, "
    "rhipsalis, epiphyllum=orquídea de cactus, disocactus, aloe aristata, aloe juvenna, cola de burro=sedum morganianum, rosario=senecio rowleyanus, cuerda de delfines, "
    "helecho de Boston=nephrolepis, culantrillo=adiantum, asplenio=nido de ave, platycerium=cuerno de alce, davallia=pata de conejo, helecho espárrago=esparraguera, "
    "aspidistra=pilistra, chlorophytum, beaucarnea=pata de elefante, cycas, ficus tineke, ficus audrey, ficus bonsái, árbol del dinero=pachira, dracaena marginata, dracaena fragrans, "
    "cordyline, yuca elefante, ravenala? , kentia howea, rhapis, sansevieria cylindrica, sansevieria trifasciata, sansevieria moonshine, "
    "anthurium clarinervium, alocasia polly, alocasia zebrina, colocasia esculenta, caladium, aglaonema roja, aglaonema silver bay, dieffenbachia camille, cóleo de interior, iresine, "
    "orquídea vanda, orquídea cattleya, orquídea dendrobium, orquídea oncidium, orquídea zapatito=paphiopedilum, orquídea cymbidium, miltonia, ludisia=orquídea joya, "
    "violeta del Cabo, gloxinia, columnea, aeschynanthus=planta del lápiz labial, streptocarpus, episcia, achimenes, clivia, amarilis, hippeastrum, jacinto (en maceta), narciso (bulbo)? ",
 4: "monstera thai constellation, monstera albo, philodendron gloriosum, philodendron melanochrysum, philodendron micans, philodendron xanadu, philodendron selloum, anthurium warocqueanum, anthurium crystallinum, "
    "hoya carnosa, hoya pubicalyx, hoya linearis, dischidia, marcgravia, rhaphidophora tetrasperma=mini monstera, epipremnum pinnatum, scindapsus pictus, syngonium albo, "
    "calathea white fusion, calathea medallion, calathea makoyana=planta pavo real, calathea rufibarba, goeppertia, maranta tricolor, stromanthe triostar, "
    "tradescantia zebrina, tradescantia nanouk, tradescantia pallida, callisia, peperomia hope, peperomia caperata, peperomia prostrata, pilea glauca, pilea involucrata, "
    "fittonia blanca, hipoestes rosa, polka dot, cóleo rojo, croton petra, croton mammy, schefflera arboricola, polyscias, aralia, fatsia japonica, fatshedera, "
    "dracaena sanderiana, dracaena compacta, dracaena reflexa, dracaena trifasciata, cordyline fruticosa, yucca rostrata, nolina, dasylirion, "
    "cactus San Pedro, cactus estrella=astrophytum, cactus erizo, ferocactus, gymnocalycium, cactus injertado=moon cactus, parodia, rebutia, notocactus, "
    "lithops, conophytum, fenestraria=dedos de bebé, pleiospilos, faucaria, haworthiopsis, aloe vera arborescens, agave, agave americana? , euphorbia trigona, euphorbia milii=corona de Cristo, "
    "tillandsia xerographica, tillandsia ionantha, vriesea, aechmea, neoregelia, cryptanthus, nidularium, billbergia, "
    "planta de la oración, planta mimosa=sensitiva=mimosa púdica, planta del café=cafeto, planta de aguacate=aguacate en maceta, planta de limón en maceta, planta de plátano enana, "
    "planta de jengibre, citronela? , geranio de olor? , kokedama? , terrario, marimo=bola de musgo, bambú acuático, papiro? , lirio de agua? , planta de acuario? ",
 5: "Epipremnum aureum, Monstera deliciosa, Dracaena trifasciata, Zamioculcas zamiifolia, Spathiphyllum wallisii, Chlorophytum comosum, Ficus elastica, Ficus lyrata, Ficus benjamina, "
    "Aspidistra elatior, Howea forsteriana, Dypsis lutescens, Chamaedorea elegans, Strelitzia reginae, Strelitzia nicolai, Philodendron hederaceum, Philodendron bipinnatifidum, "
    "Alocasia amazonica, Alocasia macrorrhiza, Calathea ornata, Calathea roseopicta, Maranta leuconeura, Peperomia argyreia, Pilea peperomioides, Hedera helix, "
    "Aglaonema commutatum, Dieffenbachia seguine, Codiaeum variegatum, Plectranthus scutellarioides, Fittonia albivenis, Hypoestes phyllostachya, Tradescantia fluminensis, "
    "Crassula ovata, Echeveria elegans, Haworthia fasciata, Aloe barbadensis, Senecio rowleyanus, Sedum morganianum, Schlumbergera truncata, Hatiora gaertneri, Rhipsalis baccifera, "
    "Nephrolepis exaltata, Adiantum capillus-veneris, Asplenium nidus, Platycerium bifurcatum, Davallia canariensis, Asparagus setaceus, Asparagus densiflorus, "
    "Anthurium andraeanum, Guzmania lingulata, Saintpaulia ionantha, Cyclamen persicum, Phalaenopsis amabilis, Hoya carnosa, Ceropegia woodii, Begonia maculata, Begonia rex, "
    "Dionaea muscipula, Nepenthes alata, Sarracenia purpurea, Drosera capensis, Pinguicula, Utricularia, Cephalotus, Darlingtonia, Heliamphora, Byblis"
},
"herramienta": {
 1: "martillo, destornillador, alicates, llave inglesa, taladro, sierra, serrucho, metro=cinta métrica, tijeras, llave fija=llave, nivel, pala, rastrillo, hacha, tenazas, lima, "
    "cúter=cutter, grapadora, pistola de silicona",
 2: "llave Allen=llave allen, llave de tubo, llave dinamométrica, llave grifa, llave de carraca=carraca, mazo, maza, cincel, formón, gubia, escoplo, cepillo de carpintero=cepillo, garlopa, "
    "lija=papel de lija, lijadora, amoladora=radial=rotaflex, sierra de calar=caladora, sierra circular, motosierra, ingletadora, atornillador=atornillador eléctrico, "
    "llave de vaso, punzón, berbiquí, barrena, broca=brocas, sargento, gato=gato hidráulico, palanca=pata de cabra=palanqueta, nivel de burbuja, plomada, escuadra, "
    "flexómetro, pie de rey=calibre, compás, soldador=soldadura, estaño, multímetro=polímetro, buscapolos, pelacables, crimpadora, "
    "pico, azada, azadón, horca=horquilla, hoz, guadaña, podadera=tijeras de podar, serrucho de poda, desbrozadora, cortacésped, carretilla, regadera, manguera, "
    "paleta=paleta de albañil, llana, espátula, rodillo, brocha, pincel, cubo, mezcladora=hormigonera, mazo de goma, cizalla, remachadora, grapadora de tapicero, "
    "pistola de calor, pistola de clavos=clavadora, compresor, aspirador industrial, escalera, banco de trabajo, tornillo de banco, caja de herramientas, "
    "tornillos? , clavos? , tacos? , cinta americana? , WD-40? , navaja suiza=navaja, multiherramienta=Leatherman",
 3: "llave de estrella, llave mixta, llave de pipa, llave Torx=torx, llave de impacto, pistola de impacto, llave de filtro, llave para lavabos, desatascador, "
    "alicates de corte, alicates de punta=alicates de punta fina, alicates universales, alicates de presión=mordaza, tenaza de carpintero, sacaclavos, botador, granete, "
    "sierra de arco=arco de sierra, sierra de costilla, sierra japonesa, serrucho de costilla, sierra de cinta, sierra de mesa, tronzadora, caladora, fresadora, router, "
    "cepillo eléctrico, garlopa, guillame, buril, formón de media caña, escofina, lima de media caña, lima redonda, lima triangular, "
    "taladro percutor, martillo percutor, martillo demoledor, martillo de bola, martillo de carpintero, martillo de orejas, martillo de encofrador, maceta, "
    "destornillador de estrella=Phillips, destornillador plano, destornillador de precisión, destornillador eléctrico, destornillador de carraca, "
    "nivel láser, medidor láser, escuadra falsa, gramil, transportador de ángulos, "
    "llana dentada, talocha, plana, fratás, paleta de enlucir, picoleta, maceta de albañil, cortador de azulejos=cortazulejos, tenaza de alicatador, tiralíneas=bota de marcar, "
    "soldador de estaño, soldador de arco, soplete, careta de soldador, electrodos, "
    "azadilla, escardillo, transplantador, plantador, sembradora, motoazada, tijera cortasetos, cortasetos, hacha de mano, hachuela, machete, motosierra de poda, sierra de poda telescópica, "
    "pinzas, pinzas de electricista, tijera de electricista, cortatubos, curvadora de tubos, terraja, llave de grifa, cortavidrios, ventosa, "
    "remachadora de rosca, grapadora de presión, pistola engrasadora, aceitera, gato de botella, gato de tijera, borriqueta, caballete",
 4: "garlopín, junteador, cepillo de molduras, guimbarda, bastrén, raspa, berbiquí manual, barrena de mano, gramil de marcar, gramil de corte, falsa escuadra, cartabón, "
    "serrucho de punta, serrucho de calar, sierra de marquetería, segueta, sierra de inglete, caja de ingletes, prensa de carpintero, sargento de apriete rápido, cárcel, "
    "torno, torno de banco, fresadora de banco, taladro de columna, esmeriladora=esmeril, piedra de afilar, piedra de esmeril, amoladora angular, pulidora, rotomartillo, multiherramienta oscilante, "
    "Dremel, minitaladro, pistola de pintura=aerógrafo, aerógrafo, lijadora orbital, lijadora de banda, decapadora, cepilladora, regruesadora, "
    "llave de bujías, llave de radios, desmontable de neumáticos, extractor, extractor de rodamientos, compresor de muelles, galgas, micrómetro, comparador, "
    "llave de cruz, gato de carretilla, elevador, puente elevador, cric, "
    "pico de minero? , zapapico, almádena, mandarria, cuña de partir leña, hacha de doble filo, azuela, tranchete, tajadera, "
    "trulla, paletín, regla de albañil, nivel de manguera, hilo de marcar, maestra, cortadora de cerámica, rayador, "
    "bieldo, horquilla de jardín, laya, legón, rastrillo de hojas, escoba de jardín, sopladora, aireador, escarificador, "
    "cortacables, pelacables automático, tenaza de engastar, comprobador de tensión, pinza amperimétrica, detector de metales? , detector de cables",
 5: "acanalador, guillame de rebajo, cepillo de contrafibra, cuchilla de raspar=cuchilla rascadora=rasqueta, rasqueta de ebanista, chaira de afilar, asentador, "
    "formón de mortaja, escoplo de mortajar, gubia en V, gubia de cuchara, cuchillo de tallar, navaja de injertar, injertadora, "
    "remachadora de pop, tenaza de remachar, punzón de marcar, puntero, cincel de piedra, bujarda, gradina, trinchante, macizo? , "
    "llave de bocas, llave de corona, llave de trinquete, llave de horquilla, llave de cadena, llave de cinta, llave de espolón, llave de gancho, llave inglesa ajustable, llave Stillson, "
    "tornillo micrométrico, calibrador de alesaje, gramil de altura, escuadra de combinación, cartabón de carpintero, "
    "termómetro láser, cámara termográfica, endoscopio de inspección, medidor de humedad, higrómetro, "
    "taladro magnético, taladro de diamante, sacabocados, perforadora de corona, coronas de taladro, "
    "pistola de grapas neumática, clavadora neumática, atornilladora de impacto neumática, llave de impacto neumática, amoladora neumática, "
    "cortadora de plasma, soldadora TIG, soldadora MIG, soldadora inverter, oxicorte, "
    "hachas de leñador, tronzador, gancho de leñador, gato de troncos, cuña de aluminio, sierra de dos mangos=tronzador de dos hombres"
},
"peinado": {
 1: "coleta, trenza=trenzas, moño, melena, flequillo, rapado=al cero=rapado al cero, media melena, pelo suelto=suelto, cresta, rastas, tupé, mullet, corte bob=bob, "
    "pixie, raya al lado=raya, pelo corto, pelo largo, calvo? ",
 2: "coleta alta, coleta baja, media coleta=semirecogido=semi recogido, moño alto, moño bajo, moño despeinado=moño messy=messy bun, moño de bailarina, castaña, "
    "trenza de raíz, trenza de espiga, trenza francesa, trenza de boxeadora=trenzas de boxeadora, trenza holandesa, trenza cosida, trenzas africanas=box braids, "
    "dos coletas=coletas, dos moños=moños de Leia=princesa Leia, chongo, recogido, ondas, rizos, tirabuzones, afro, permanente, alisado=alisado japonés=pelo liso, "
    "degradado=fade, degradado bajo=low fade, mid fade, skin fade, undercut, buzz cut=rapado militar, corte militar, corte de taza=tazón=corte tazón, "
    "flequillo cortina=curtain bangs, flequillo recto, flequillo abierto, flequillo de lado, flequillo francés, capas=corte a capas, shag, wolf cut, lob, "
    "corte garçon=garçon, pelo a lo chico, rapado de lado=rapado lateral, mohicano, tupé de Elvis=pompadour, quiff, engominado=pelo engominado, peinado hacia atrás=para atrás, "
    "raya en medio, raya al lado, cola de caballo, ponytail, coleta de lado, trenza de lado, tiara de trenzas, corona de trenzas, "
    "pelo de punta=de punta, pincho=pinchos, cresta punk, rapado mohicano, calvo=calva, rizado, ondulado, liso, encrespado, "
    "pelo de recién levantado=despeinado, mechas=mechas californianas=balayage, babylights, reflejos, tinte, decoloración=decolorado=rubio platino, ombré, pelo de colores, "
    "extensiones, peluca, postizo, crepado=cardado, volumen, coleta de mazo? , cola de rata? ",
 3: "moño francés=chignon, banana=moño banana, moño de rosca, moño de trenza, moño torcido, moño de pan, top knot, half bun=medio moño, "
    "trenza de cuatro, trenza de cinco, trenza de cascada=cascada, trenza de pez=espiga, trenza de cuerda, trenza de burbujas=bubble braid, coleta de burbujas, "
    "trenzas cosidas=cornrows, twists=giros senegaleses=senegalese twists, locs=dreadlocks, bantu knots=nudos bantú, puff=afro puff, wash and go, "
    "rizo definido=rizos definidos, tirabuzón=tirabuzones de Shirley Temple, rulos, ondas al agua, ondas de playa=beach waves, ondas hollywood, ondas marcel, "
    "corte pixie largo, pixie cut, bixie, bob francés, bob asimétrico, bob invertido, long bob, corte recto, corte en V, corte en U, corte en capas largas, "
    "butterfly cut, octopus cut, hime cut, jellyfish cut, corte medusa, corte mariposa, "
    "fade alto, taper fade, burst fade, drop fade, temple fade, crew cut, Ivy League, caesar cut=corte César, french crop, side part=raya lateral, slick back, "
    "man bun=moño masculino, samurai, top knot masculino, flow, curtain hair=raya en medio de los 90, corte de los 90, corte de Bieber=Justin Bieber, corte de Beckham? , "
    "peinado de Leia, peinado de Daenerys, peinado de Elsa=trenza de Elsa, peinado de Rapunzel, peinado de Cleopatra, peinado de Amy Winehouse=beehive=colmena, peinado colmena, "
    "rodete, peineta=peinado con peineta, moño flamenco=moño de flamenca, moño de la Pantoja? , caracolillo=caracoles, rizo en la frente, "
    "rapado parcial, sidecut, nape undercut, mullet moderno, rattail=cola de rata, coleta de samurái, coleta de torero=coleta del torero, rastas de colores",
 4: "rolled bangs, victory rolls, pin curls, finger waves, ondas al agua años 20, peinado años 50, peinado años 60, peinado años 80, permanente de los 80, "
    "pompadour moderno, ducktail=cola de pato, jellyroll, flat top, hi-top fade, high and tight, horseshoe flat top, "
    "dreadlocks freeform, sisterlocks, faux locs, butterfly locs, goddess braids, fulani braids, ghana braids, knotless braids, crochet braids, Havana twists, passion twists, "
    "finger coils, two-strand twist, flat twist, twist out, braid out, silk press, "
    "moño de Grace Kelly, moño de Audrey Hepburn, coleta de Ariana Grande, moño de Rosalía? , trenzas de Pippi Calzaslargas=Pippi, coletas de Heidi? , coleta de Mulán, "
    "peinado de Marge Simpson, pelo de Goku=pelo de Súper Saiyan, pelo de Vegeta, pelo de Naruto, pelo de Tintín=tupé de Tintín, cresta de Neymar? , "
    "trenza de corona, trenza halo, trenza milkmaid, coronita de trenzas, trenza infinita, trenza de lazo, trenza de serpiente, trenza zigzag, "
    "semirecogido con trenzas, medio moño con trenza, coleta invertida=topsy tail, coleta de caballo con volumen, coleta con lazo, "
    "corte asimétrico, corte desfilado, corte desmechado, corte escalado, corte en punta, corte navaja, corte a tijera, corte a máquina",
 5: "moño Gibson, peinado pompadour victoriano, peinado de la Belle Époque, peinado de María Antonieta=pouf, peinado a lo garçon de los 20, bob cut de Louise Brooks, "
    "peinado de Farrah Fawcett=Farrah, peinado de Rachel (Friends)=The Rachel, Rachel, peinado de Jennifer Aniston, peinado de Lady Di, peinado de Twiggy, "
    "peinado de Elvis, peinado de los Beatles=mop top, tupé de James Dean, pelo de Einstein, peinado de Bob Marley, afro de Angela Davis, pelo de Don King, "
    "flequillo de Cleopatra, flequillo Bettie Page, flequillo de Zooey Deschanel? , peinado de Amélie, peinado de Uma Thurman en Pulp Fiction, "
    "mohicano de Travis Bickle, peinado de Vegeta (llamarada), cresta iroquesa, coleta de chonmage=chonmage, peinado de geisha, shimada, "
    "trenza de cuatro cabos, trenza de siete cabos, trenza de Rapunzel, trenza cola de pez doble, trenza de holandesa doble=dutch braids, "
    "trenzas de boxeadora de Kim Kardashian? , coleta tirante=sleek ponytail, moño tirante=sleek bun, efecto mojado=wet look, slicked back"
},
"cancion_queen": {
 1: "Bohemian Rhapsody, We Will Rock You, We Are the Champions=Champions, Don't Stop Me Now, Another One Bites the Dust, Somebody to Love, I Want to Break Free, Under Pressure, "
    "Radio Ga Ga, Killer Queen, The Show Must Go On, Love of My Life, Who Wants to Live Forever, Bicycle Race, A Kind of Magic",
 2: "Crazy Little Thing Called Love, I Want It All, Innuendo, Too Much Love Will Kill You, You're My Best Friend, Fat Bottomed Girls, Princes of the Universe, Flash, "
    "Hammer to Fall, Barcelona, Seven Seas of Rhye, Save Me, Spread Your Wings, These Are the Days of Our Lives, One Vision, Friends Will Be Friends, Tie Your Mother Down, "
    "Now I'm Here, The Great Pretender, Heaven for Everyone, I'm Going Slightly Mad, Breakthru, The Miracle, Scandal, Headlong, It's a Hard Life, Las Palabras de Amor, "
    "Play the Game, Body Language, Back Chat, Calling All Girls, Good Old-Fashioned Lover Boy, Keep Yourself Alive, Liar, Stone Cold Crazy, Brighton Rock, Sheer Heart Attack, "
    "'39=39, Prophet's Song, Death on Two Legs, Lazing on a Sunday Afternoon, Sweet Lady, Seaside Rendezvous, Love of My Life (live)? , White Queen, Ogre Battle, "
    "Mustapha, Jealousy, Dreamer's Ball, Get Down Make Love, It's Late, We Are the Champions (single)? , Mother Love, No-One but You, You Don't Fool Me, Let Me Live, "
    "I Was Born to Love You, Made in Heaven, A Winter's Tale, Pain Is So Close to Pleasure, Gimme the Prize, Don't Lose Your Head, One Year of Love, Mustapha? , Vultan's Theme? ",
 3: "Bohemian Rhapsody (película)? , Doing All Right, Great King Rat, My Fairy King, Liar, The Night Comes Down, Modern Times Rock 'n' Roll, Son and Daughter, Jesus, Seven Seas of Rhye (instrumental)? , "
    "Procession, Father to Son, White Queen (As It Began), Some Day One Day, The Loser in the End, The March of the Black Queen, Funny How Love Is, Nevermore, The Fairy Feller's Master-Stroke, "
    "Flick of the Wrist, Lily of the Valley, Tenement Funster, In the Lap of the Gods, Misfire, Bring Back That Leroy Brown, She Makes Me, Stone Cold Crazy, Dear Friends, "
    "I'm in Love with My Car, Love of My Life, Good Company, The Prophet's Song, God Save the Queen, Tie Your Mother Down, You Take My Breath Away, Long Away, The Millionaire Waltz, "
    "Drowse, Teo Torriatte, White Man, Sheer Heart Attack, All Dead All Dead, Spread Your Wings, Fight from the Inside, Who Needs You, My Melancholy Blues, Mustapha, Dreamer's Ball, "
    "Fun It, Leaving Home Ain't Easy, Don't Stop Me Now, More of That Jazz, If You Can't Beat Them, Let Me Entertain You, In Only Seven Days, Dead on Time, "
    "Need Your Loving Tonight, Coming Soon, Sail Away Sweet Sister, Rock It, Don't Try Suicide, Dragon Attack, Football Fight, Ming's Theme, The Hero, Flash's Theme, "
    "Staying Power, Dancer, Cool Cat, Life Is Real, Put Out the Fire, Action This Day, Las Palabras de Amor (The Words of Love), Tear It Up, Man on the Prowl, Machines, Keep Passing the Open Windows, "
    "Is This the World We Created, Gimme the Prize, Pain Is So Close to Pleasure, One Year of Love, Don't Lose Your Head, Was It All Worth It, Party, Khashoggi's Ship, Rain Must Fall, My Baby Does Me, "
    "Ride the Wild Wind, All God's People, Bijou, Delilah, The Hitman, Don't Try So Hard, Mother Love, It's a Beautiful Day, My Life Has Been Saved, You Don't Fool Me, Yeah, Let Me Live, "
    "Face It Alone, Thank God It's Christmas, Love Kills, Golden Boy? , Barcelona (Freddie Mercury)=Barcelona, The Golden Boy, How Can I Go On, Living on My Own, Mr. Bad Guy, Time Waits for No One, "
    "Made in Heaven, I Was Born to Love You (Freddie Mercury)? , In My Defence, The Great Pretender (Freddie Mercury), No More Brothers? , Heaven for Everyone (The Cross)? ",
}
})

MANO.update({
"posicion_deporte": {
 1: "portero=guardameta=arquero, defensa, delantero, centrocampista=medio=mediocampista, lateral, central, extremo, pívot, base, alero, escolta, líbero, colocador, "
    "punta=delantero centro=nueve=9, mediocentro, cierre",
 2: "lateral derecho, lateral izquierdo, carrilero, defensa central=central, libre, stopper, mediocentro defensivo=pivote=cinco, interior, mediapunta=enganche=diez=10, media punta, "
    "falso nueve, extremo derecho, extremo izquierdo, segundo delantero, ariete, sweeper, volante, "
    "ala-pívot=ala pívot, base (baloncesto), escolta (baloncesto), alero (baloncesto), pívot (baloncesto), sexto hombre, "
    "opuesto, receptor=receptor-atacante, central (voleibol), líbero (voleibol), punta (voleibol), "
    "portero de balonmano, extremo de balonmano, lateral de balonmano, central de balonmano, pivote de balonmano, "
    "pilier=pilar, talonador=hooker, segunda línea, tercera línea=flanker, ocho=número 8, medio melé=medio de melé, apertura=fly-half, centro (rugby), ala (rugby), zaguero=full-back, "
    "pitcher=lanzador, cátcher=receptor, bateador, primera base, segunda base, tercera base, campocorto=shortstop, jardinero, "
    "quarterback=mariscal de campo, running back, wide receiver=receptor abierto, tight end, linebacker, cornerback, safety, kicker=pateador, "
    "ala (fútbol sala)=ala, cierre (fútbol sala), pívot (fútbol sala), portero-jugador, "
    "delantero de hockey, defensa de hockey, portero de hockey, "
    "drive=jugador de derecha=derecha, revés=jugador de revés (pádel), "
    "líder (ciclismo)=jefe de filas, gregario, escalador, sprinter=esprínter, rodador, clasicómano, contrarrelojista, lanzador (ciclismo)=lanzador de sprint, "
    "timonel, remero, proa, popa, patrón=caña, trimmer, "
    "jinete? , capitán, suplente=reserva, entrenador? , árbitro? ",
 3: "carrilero derecho, carrilero izquierdo, lateral ofensivo, central zurdo, líbero (fútbol), stopper, centrocampista defensivo, centrocampista ofensivo, box-to-box=todocampista, "
    "mediocentro organizador=regista, regista, trequartista, interior derecho, interior izquierdo, extremo invertido, segundo punta, delantero centro de referencia, nueve y medio, "
    "media punta (fútbol sala)? , portero suplente, tercer portero, "
    "point guard=base, shooting guard=escolta, small forward=alero, power forward=ala-pívot, center=pívot, combo guard, swingman, stretch four, "
    "opuesto (voleibol)=diagonal, central (voleibol)=bloqueador central, receptor punta, zaguero (voleibol)? , "
    "extremo izquierdo (balonmano), lateral derecho (balonmano), central (balonmano), pivote (balonmano), especialista defensivo, "
    "pilier izquierdo, pilier derecho, segunda línea (rugby), flanker, número 8, medio de melé, apertura (rugby), primer centro, segundo centro, wing=ala, zaguero (rugby), "
    "lanzador abridor, lanzador relevista=relevista, cerrador=closer, bateador designado=designado, jardinero izquierdo, jardinero central, jardinero derecho, utility, "
    "offensive tackle, guard, center (fútbol americano), defensive end, defensive tackle, nose tackle, free safety, strong safety, punter, long snapper, fullback, "
    "goleador, ala-pívot (fútbol sala), universal, "
    "portero (waterpolo), boya (waterpolo)=boya, extremo (waterpolo), defensa (waterpolo), "
    "delantero centro (hockey hierba), medio (hockey hierba), líbero (hockey hierba), "
    "drive (pádel), revés (pádel), saque y volea? , fondista (tenis)? , doblista? , "
    "primer remero, stroke=marca, bow=proa (remo), timonel de remo, timonel de vela, proel, caña (vela), táctico, navegante, "
    "pivot (baloncesto 3x3)? , jammer, blocker, pivot (roller derby), "
    "centrocampista de contención, medio de cierre, cinco, ocho (fútbol), seis, siete, once? , doce=jugador número 12=afición? ",
 4: "lateral largo, lateral corto, extremo zurdo, extremo diestro, delantero móvil, delantero tanque, killer=matador, "
    "líbero de los 80, marcador central, marcador de punta, volante de marca, volante de creación, volante mixto, doble cinco, doble pivote, "
    "seguro (fútbol)? , libero (Franz Beckenbauer)? , catenaccio? , "
    "wing (rugby 7), scrum-half, fly-half, inside centre, outside centre, loosehead prop, tighthead prop, blindside flanker, openside flanker, lock, "
    "first baseman, second baseman, third baseman, left fielder, center fielder, right fielder, starting pitcher, setup man, "
    "middle linebacker, outside linebacker, slot receiver, edge rusher, holder, returner=retornador, "
    "outside hitter, middle blocker, setter, libero (voleibol), opposite, defensive specialist, "
    "pivote (rugby league)? , hooker (rugby league), loose forward, five-eighth, "
    "fly, base, back, spiker (cheerleading)? , flyer=voladora (cheerleading), base (cheerleading), "
    "corredor (béisbol), corredor emergente, bateador emergente, receptor suplente, "
    "goalkeeper (hockey hielo), left wing, right wing, centre (hockey hielo), defenceman, "
    "seeker=buscador (quidditch)=buscador, guardián (quidditch)=guardián, cazador (quidditch)=cazador, golpeador (quidditch)=golpeador, liniero=lineman",
}
})
MANO["arreglar"] = {
 1: "mecánico=mecánica, fontanero=fontanera, electricista, carpintero=carpintera, albañil, técnico=técnico de reparaciones, manitas, zapatero, relojero, médico=doctor, dentista, "
    "costurera=modista=sastre, informático=técnico informático, cerrajero, pintor? , cirujano=cirujana",
 2: "técnico de lavadoras=técnico de electrodomésticos, reparador, chapista, pintor de coches, electricista del coche=electricista de automoción, mecánico de motos, mecánico de bicis=bicicletero, "
    "mecánico de aviones=mecánico de aviación, técnico de mantenimiento=mantenimiento, conserje, portero? , soldador, herrero, tapicero, ebanista, restaurador=restauradora, cristalero=vidriero, "
    "antenista, técnico de televisores=técnico de tele, técnico de móviles, técnico de ordenadores, técnico del aire acondicionado=técnico de climatización, calefactor? , gasista=técnico del gas, "
    "técnico de calderas, frigorista, técnico de ascensores, afinador de pianos=afinador, lutier=luthier, joyero, óptico, ortopeda, protésico dental, fisioterapeuta=fisio, osteópata, quiropráctico, "
    "veterinario, enfermero=enfermera, traumatólogo, cardiólogo, psicólogo? , peluquero? , costurero, arreglos de ropa=modista de arreglos, zapatero remendón, afilador, "
    "techador=tejador, colocador de pladur=pladurista, solador, alicatador, escayolista, yesero, parquetista, cerrajero de coches, cristalero de coches, neumáticos=cambiador de ruedas, "
    "técnico de impresoras=técnico de fotocopiadoras, técnico de cajeros, técnico de Movistar=técnico de fibra, técnico de telecomunicaciones, ingeniero? , jardinero? ",
 3: "herrador=herrero de caballos, guarnicionero, talabartero, curtidor? , encuadernador, restaurador de libros, restaurador de arte=conservador, restaurador de muebles, dorador, barnizador, "
    "relojero de torre, reparador de relojes de cuco, afinador de órganos, organero, reparador de instrumentos, técnico de guitarras=luthier de guitarras, reparador de acordeones, "
    "técnico de sonido, técnico de iluminación, técnico de cine=proyeccionista, técnico de electrónica, reparador de radios, reparador de consolas, técnico de drones, "
    "mecánico de barcos=mecánico naval, calafate, carpintero de ribera, velero=reparador de velas, redero=rederas, cordelero? , "
    "mecánico de trenes, mecánico de camiones, mecánico de tractores, mecánico agrícola, mecánico de maquinaria pesada, mecánico de karts, mecánico de Fórmula 1=mecánico de boxes, "
    "técnico de paneles solares, técnico de aerogeneradores, técnico de piscinas, técnico de riego, pocero, desatascador=desatascos, deshollinador, limpiachimeneas, "
    "electromecánico, técnico de mantenimiento industrial, mecánico industrial, ajustador, tornero, fresador, matricero, técnico de frío industrial, técnico de grúas, "
    "técnico de ascensores, técnico de escaleras mecánicas, técnico de puertas automáticas, técnico de persianas, reparador de persianas, técnico de toldos, "
    "técnico de electromedicina, técnico de rayos X, técnico de audífonos=audioprotesista, ortesista, protésico, técnico ortopédico, "
    "podólogo, dermatólogo? , oftalmólogo, optometrista, logopeda, terapeuta ocupacional, quiropodista, masajista, "
    "veterinario de caballos, cirujano veterinario, cirujano plástico, neurocirujano, cirujano cardíaco, traumatólogo deportivo, ortodoncista, endodoncista, "
    "restaurador de coches clásicos, chapista-pintor, reparador de lunas, técnico de baterías, técnico de neumáticos, alineador? , mecánico de patinetes, "
    "reparador de calzado, reparador de bolsos, reparador de maletas, reparador de paraguas, reparador de cremalleras, reparador de joyas, ceramista restaurador, kintsugi",
 4: "zurcidor=zurcidora, remendón, componedor? , lañador, estañador, afilador ambulante, paragüero, sillero=reparador de sillas de enea, colchonero, esterero, cestero, tonelero, "
    "hojalatero, calderero, chatarrero? , campanero, fundidor de campanas, vidriero de vitrales=vitralista, restaurador de vidrieras, cantero, restaurador de piedra, marmolista, "
    "techador de pizarra=pizarrista, tejador de paja=techador de paja, estuquista, esgrafiador, pintor de fachadas? , pocero? , "
    "técnico de máquinas recreativas, técnico de pinball, técnico de tragaperras, técnico de vending, técnico de máquinas de café, técnico de máquinas de coser, "
    "reparador de máquinas de escribir, reparador de cámaras, reparador de tocadiscos, reparador de VHS, reparador de juguetes, reparador de muñecas=hospital de muñecas, "
    "reparador de bicicletas eléctricas, reparador de patinetes eléctricos, reparador de sillas de ruedas, técnico ortoprotésico, "
    "mecánico de helicópteros, técnico de aviónica, mecánico de motores de avión, técnico de satélites, técnico de radares, técnico de submarinos, "
    "buzo profesional=buzo, buzo de reparación, soldador submarino, técnico de cableado submarino, "
    "electricista de alta tensión, liniero, técnico de subestaciones, técnico de redes, técnico de fibra óptica, técnico de antenas, técnico de telefonía, "
    "técnico de laboratorio? , técnico de equipos médicos, técnico de diálisis, técnico de anestesia, "
    "huesero=curandero, algebrista? , sacamuelas, barbero-cirujano, sangrador, cirujano barbero",
 5: "afinador de clavecines, restaurador de autómatas, restaurador de relojes de torre, restaurador de órganos, restaurador de carruseles, restaurador de neones, rotulista de neón, "
    "restaurador de máquinas de pinball, restaurador de jukebox, restaurador de radios antiguas, restaurador de consolas retro, restaurador de ordenadores antiguos, "
    "conservador de textiles, conservador de papel, conservador de fotografía, restaurador de películas, conservador de pintura mural, restaurador de mosaicos, restaurador de iconos, "
    "restaurador de abanicos, restaurador de tapices, restaurador de alfombras, restaurador de marcos, restaurador de lámparas, restaurador de muñecas antiguas, restaurador de caballitos de madera, "
    "tonelero de barricas, carretero, carpintero de carros, guarnicionero de sillas de montar, herrador de bueyes, cardador, batanero? , "
    "afilador de patines, afilador de cuchillos japoneses=togishi, pulidor de espadas, armero, espadero, cuchillero, cerrajero de cajas fuertes, "
    "técnico de órganos electrónicos, técnico de sintetizadores, técnico de amplificadores, técnico de baterías (instrumento), luthier de violines, arquetero, "
    "técnico de cohetes? , técnico de lanzaderas? , técnico de aceleradores de partículas, técnico de reactores nucleares, técnico de planetarios, "
    "saw doctor=doctor de sierras, millstone dresser=picador de muelas de molino, picapedrero de molinos, molinero"
}

MANO.update({
"cancion_melendi": {
 1: "Caminando por la vida, Tu jardín con enanitos, Destino o casualidad, Lágrimas desordenadas, Con solo una sonrisa, Barbie de extrarradio, Calle la pantomima, Sin noticias de Holanda, "
    "Un violinista en tu tejado, Volvamos a empezar, Cheque al portamor, Desde mi ventana, Hablando en plata",
 2: "Kisiera yo saber=Quisiera yo saber, Piratas del bar Caribe, Vuelvo a traficar, Novia de ida y vuelta, Tocado y hundido, Como una vela, Déjala que baile, Cenizas en la eternidad, "
    "El arrepentido, Cuestión de prioridades, La casa no es igual, Quítate las gafas, Yo me veo contigo, Mi código postal, La promesa",
 3: "Que el cielo espere sentao, Curiosa la cara de tu padre, Mientras no cueste trabajo, Un alumno más, Lágrimas desordenadas (álbum), Volvamos a empezar (álbum), 10 años sin noticias de Holanda, "
    "Ahora (álbum)=Ahora, Quítate las gafas (álbum), Sin noticias de Holanda (álbum), Destino o casualidad (con Ha*Ash)=Destino o casualidad con Ha Ash",
},
"cancion_gaga": {
 1: "Poker Face, Bad Romance, Just Dance, Shallow, Alejandro, Telephone, Born This Way, Paparazzi, Rain on Me, Abracadabra, Die with a Smile, Hold My Hand, Bloody Mary, Applause, Million Reasons",
 2: "LoveGame, Judas, The Edge of Glory, You and I, Marry the Night, Always Remember Us This Way, Stupid Love, Perfect Illusion, Joanne, Dance in the Dark, Speechless, Monster, "
    "Eh Eh=Eh, Eh (Nothing Else I Can Say), Beautiful Dirty Rich, Do What U Want, G.U.Y., Venus, Dope, Til It Happens to You, John Wayne, A-Yo, Diamond Heart, Sour Candy, 911, "
    "Babylon, Free Woman, Alice, Enigma, Replay, 1000 Doves, Sine from Above, Fun Tonight, Plastic Doll, Chromatica, Disease, Garden of Eden, Mayhem, Vanish into You, Zombieboy, "
    "Killah, How Bad Do U Want Me, Shadow of a Man, The Dead Dance, Perfect Celebrity, Kill for Love, Blade of Grass, Don't Call Tonight, LoveDrug, Summerboy, Boys Boys Boys, "
    "Starstruck, The Fame, Money Honey, Brown Eyes, I Like It Rough, Disco Heaven, Again Again, Paper Gangsta, Teeth, So Happy I Could Die, Hair, Scheiße, Bad Kids, Highway Unicorn, "
    "Heavy Metal Lover, Electric Chapel, Government Hooker, Scheisse, Bloody Mary, Black Jesus + Amen Fashion=Black Jesus, Fashion of His Love, The Queen, Yoü and I, Aura, Artpop, Swine, Sexxx Dreams, "
    "Jewels n' Drugs, Manicure, Donatella, Fashion!, Mary Jane Holland, Gypsy, Dope, Diamond Heart, Angel Down, Sinner's Prayer, Come to Mama, Hey Girl, Grigio Girls, Just Another Day, "
    "Is That Alright, I'll Never Love Again, Look What I Found, Music to My Eyes, Heal Me, Shallow (A Star Is Born), Hold My Hand (Top Gun), Bloody Mary (Wednesday)=baile de Wednesday, "
    "The Cure, Your Love Is My Drug? , Lady Marmalade? , Cheek to Cheek, Anything Goes, I Can't Give You Anything but Love, Love for Sale, I Get a Kick Out of You, Smile (Harlequin), "
    "Harlequin, Folie à Deux, Happy Mistake, Good Morning, Get Happy, Oh When the Saints, World on a String, The Joker, That's Entertainment",
}
})
MANO.update({
"excusa_tarde": {
 1: "tráfico=atasco=había tráfico=había mucho tráfico, el metro=el metro se ha averiado=avería del metro, el autobús=el bus=perdí el bus=se me escapó el autobús, "
    "no ha sonado el despertador=el despertador=me he dormido=me quedé dormido=se me pegaron las sábanas, el tren=Renfe=retraso del tren, aparcar=no encontraba aparcamiento=aparcamiento, "
    "el perro=sacar al perro, mis hijos=los niños=llevar a los niños al cole, estaba enfermo=me encontraba mal=enfermo, se me ha olvidado algo=me he dejado las llaves=las llaves, "
    "el médico=tenía médico=cita médica, un accidente=ha habido un accidente, una avería=se me ha estropeado el coche=avería del coche, ya voy=estoy llegando",
 2: "huelga=huelga de metro=huelga de autobuses=huelga de Renfe, obras=había obras, corte de calle=calle cortada, manifestación, pinchazo=pinché una rueda=rueda pinchada, sin gasolina=me quedé sin gasolina, "
    "lluvia=llovía=estaba lloviendo, nieve=nevaba, temporal, niebla, calor? , apagón=se fue la luz, sin batería=se me murió el móvil=el móvil sin batería, el GPS=me perdí=me he perdido, "
    "no encontraba el sitio, me equivoqué de dirección=me equivoqué de calle, me equivoqué de hora, me equivoqué de día, pensaba que era a otra hora, cambio de hora=el cambio de hora, "
    "me llamó mi madre=mi madre, una llamada=tenía una llamada, una reunión=reunión, el jefe? , una urgencia=urgencia familiar, mi abuela=mi abuelo, un entierro=funeral, "
    "el gato=el gato estaba malo, el canguro=la canguro no llegaba, la guardería, la ducha=no había agua caliente, se me cortó el agua, el fontanero=esperando al técnico=esperando al de Movistar, "
    "un paquete=esperando un paquete=el repartidor, Amazon, el portero, el ascensor=me quedé encerrado en el ascensor, la puerta=no podía salir de casa=se me atascó la puerta, "
    "control policial=me paró la policía=la Guardia Civil, multa, control de alcoholemia, un examen=tenía examen, el dentista, la regla=dolor de regla, resaca=tenía resaca, "
    "migraña=dolor de cabeza, diarrea=problemas de estómago=me sentó mal la cena=no salía del baño, me manché la camisa=me tuve que cambiar=la ropa, no encontraba qué ponerme, "
    "el maquillaje, el pelo=me estaba secando el pelo, el tinte, la plancha, el café, el desayuno, la cola de la panadería, la cola del súper, el cajero, el banco",
 3: "el Cercanías=Cercanías=Rodalies, el ave=AVE, el avión=retraso del vuelo=vuelo retrasado, el ferry, el taxi=no pasaba ningún taxi, el Uber=Cabify, el patinete=se me acabó la batería del patinete, "
    "el Bicing=BiciMAD=no había bicis, la bici=pinché la bici=se me salió la cadena, el carril bici, el semáforo=semáforos, un ciclista, un peatón, una procesión, una boda, un rodaje, "
    "la maratón=carrera popular, el Orgullo, la cabalgata, las fiestas, un partido=fútbol, la visita del Papa=visita oficial, el Rey=visita del Rey, Sánchez? , un concierto, "
    "un atasco en la M-30=M-30, la A-6=A-6, la A-1, la M-40, la AP-7, la Castellana, la Diagonal, la Gran Vía, la rotonda, la ITV, el peaje, "
    "una vaca en la carretera=animales en la carretera, ovejas en la carretera=rebaño, jabalíes, un ciervo, gaviotas? , palomas? , "
    "me robaron=me han robado la cartera, perdí la cartera, perdí el móvil, perdí las gafas, perdí la tarjeta del metro, se me cayó el móvil al váter, "
    "ayudé a una señora=ayudé a alguien, una anciana, un niño perdido, salvé a un gato, había un herido, presencié un robo, un incendio=bomberos, inundación, "
    "un terremoto, un apocalipsis zombi? , abducción alienígena? , me secuestraron? , el perro se comió los deberes? , "
    "me quedé hablando con alguien, me encontré a un amigo, mi ex, mi suegra, la vecina, el portero me entretuvo, "
    "el Wordle, el Sabihondo=estaba jugando al Sabihondo, una serie=un capítulo más, Netflix, TikTok=me quedé mirando TikTok, Instagram, el móvil, "
    "no sonó la alarma porque el móvil se actualizó=actualización del móvil, el despertador estaba en silencio=modo silencio, puse la alarma a las PM=alarma PM, "
    "dormí mal=insomnio, pesadillas, sonambulismo? , me desperté pronto y me volví a dormir=volví a dormirme, cinco minutos más",
 4: "los astros=Mercurio retrógrado, la luna llena, el karma, mala suerte, un gato negro, era martes y 13, tenía que pasar, "
    "la cafetera explotó, la tostadora, el horno, se me quemó la comida, la lavadora inundó la cocina, la caldera, el termo, una fuga de gas, olía a gas, "
    "el niño vomitó=vómito, el niño se puso malo, la fiebre del niño, piojos, el pañal, el biberón, el cole llamó, "
    "la reunión anterior se alargó=se alargó la reunión, otra reunión, un cliente, un proveedor, el correo, el Teams=Teams no funcionaba, Zoom, el ordenador se actualizó=actualización de Windows=Windows Update, "
    "la VPN, el wifi=se cayó internet=sin internet, la contraseña, me bloquearon la cuenta, el ascensor estaba averiado, la escalera mecánica, el torno del metro, "
    "un desfile militar, el 12 de octubre, la Vuelta (ciclismo)=La Vuelta, el Tour, el rally, la Fórmula 1, Moto GP, la San Silvestre, el maratón de Madrid, "
    "la operación salida, la operación retorno, el puente, el festivo, la DANA=DANA, la borrasca, el viento, la calima, el granizo, "
    "un bache, una piedra, una zanja, un socavón, la grúa se llevó el coche=grúa, me encerró otro coche=coche en doble fila=doble fila, el coche no arrancaba=batería del coche, "
    "las llaves dentro del coche, las llaves dentro de casa, la cerradura, el candado de la bici, el portal, el telefonillo, el vecino del quinto",
 5: "un eclipse, una plaga de langostas? , la Inquisición? , la invasión marciana? , me abdujeron, me perdí en el Ikea=Ikea, me quedé atrapado en el Primark, la rebajas=rebajas, el Black Friday, "
    "el tiempo es relativo=Einstein, viajé en el tiempo, el DeLorean, no existe la puntualidad, la hora española, horario de verano, zona horaria=jet lag, "
    "estaba en Canarias (una hora menos)=Canarias, Portugal (una hora menos), el huso horario, "
    "el tío del coche de delante=el de delante, un domingo conduciendo, un señor con sombrero=un abuelo con sombrero, un tractor=un tractor en la carretera, un camión de la basura, la barredora, "
    "la mudanza, la obra del vecino, el taladro del vecino, me quedé sin luz en la escalera, la escalera del metro, el abono de transporte no funcionaba=la tarjeta del metro, "
    "la boda de mi primo, el bautizo, la comunión, el cumpleaños, la cena de empresa, la despedida, la noche anterior, "
    "se me rompió el tacón=tacón, se me rompió la cremallera, se me rompieron las medias, se me cayó un botón, me caí, me torcí el tobillo, me picó una avispa"
},
"escritorio": {
 1: "ordenador=ordenador portátil=portátil=PC, lámpara=flexo, bolígrafo=boli=bolis, lápiz=lápices, libreta=cuaderno, teclado, ratón, pantalla=monitor, papeles=folios, agenda, "
    "post-it=pósit, grapadora, móvil, taza=taza de café=café, botella de agua=agua, calculadora, cubilete=portalápices, libros, planta",
 2: "alfombrilla, cargador=cables=cable, auriculares, altavoces, webcam, impresora, regla, goma, sacapuntas, típex=corrector, subrayador=fosforitos, rotuladores, tijeras, celo, pegamento, "
    "carpeta=carpetas, archivador, bandeja=bandeja de papeles, clips, chinchetas, calendario, foto=fotos=marco de fotos, figura=figuras=figuritas=Funko=Funko Pop, peluche, vela, ambientador, "
    "pañuelos=clínex, gafas, crema de manos, cacao, gel hidroalcohólico, caramelos=chuches, galletas, migas, envoltorios, vaso, termo, "
    "silla, cajón=cajones, cajonera, estantería, corcho=tablón de corcho, pizarra, reloj, despertador, pendrive=USB, disco duro, regleta, ladrón (enchufe)=ladrón, "
    "tablet, Kindle, mando, consola? , mando de la consola, cascos, micrófono, soporte del portátil=elevador, reposamuñecas, reposapiés, "
    "llaves, cartera, monedas, pinza de pelo=gomas del pelo, anillos? , reloj de pulsera, polvo, cenicero, mechero, "
    "deberes, apuntes, exámenes, libro de texto, diccionario, estuche, mochila, tupper? , fruta, plátano, manzana, latas=lata de refresco, Red Bull, Monster",
 3: "trofeo, medalla, diploma, globo terráqueo, bola del mundo, lupa, pisapapeles, abrecartas, sellos, tampón, sobres, tarjetas de visita, tarjetero, "
    "lámpara de lava, lámpara de sal, difusor, incienso, cactus, suculenta, bonsái, terrario, pecera, péndulo de Newton, cubo de Rubik, antiestrés=pelota antiestrés, fidget spinner, "
    "Tamagotchi, figura de Star Wars, Lego, figura de anime, muñeco de Bob Esponja? , gato de la suerte=Maneki-neko, Buda, amuleto, piedra, conchas, "
    "post-its pegados en la pantalla, lista de tareas, planificador, bullet journal, calendario de Mr. Wonderful=Mr. Wonderful, agenda escolar, horario, "
    "ventilador, calefactor, humidificador, purificador de aire, lámpara LED, tira LED, luz de anillo=aro de luz, "
    "tableta gráfica, lápiz digital, segunda pantalla, portátil del trabajo, hub USB, adaptador, base de carga, cargador inalámbrico, smartwatch, "
    "mesa=tablero, mantel? , salvamantel? , posavasos, taza de té, tetera, cafetera, cápsula de café, termo de mate=mate, "
    "papelera, pañuelos usados, recibos, tickets, facturas, cartas, dibujos de los niños=dibujos, manualidades, plastilina, purpurina, "
    "cuerdas de guitarra? , púas? , partituras, metrónomo, auriculares de estudio, mesa de mezclas, micrófono de podcast",
 4: "escritorio elevable=standing desk, alfombrilla XXL, teclado mecánico, teclado RGB, ratón vertical, trackball, Stream Deck, cámara de documentos, escáner, plastificadora, destructora de papel, "
    "organizador de cables, bandeja de cables, regleta con USB, SAI=UPS, router, repetidor wifi, NAS, Raspberry Pi, Arduino, soldador, estaño, multímetro, "
    "lámpara de arquitecto, flexo de brazo, lámpara Pixar=lámpara de Pixar, lámpara de banquero=lámpara verde, lámpara Tiffany, "
    "tintero, pluma estilográfica, plumín, papel secante, sello de lacre, lacre, pergamino, carta antigua, máquina de escribir, "
    "bola de cristal, reloj de arena, astrolabio, brújula, mapa, atlas, telescopio pequeño, microscopio, calavera=calavera decorativa, vela de cera, "
    "cuadro, póster, espejo, lámina, vinilo, tocadiscos, radio, walkman, iPod, discman, cintas de casete, CDs, DVDs, juegos de la Play, Game Boy, "
    "dados de rol, cartas Magic=cartas de Magic, cartas Pokémon, figuras de Warhammer, pinturas de modelismo, pinceles, cutter de modelismo, maqueta, "
    "ceniza? , colillas? , vapeador=vaper, chicles, pipas, cáscaras de pipas, bolsa de patatas, tazas sucias, platos sucios, cucharillas, mondas de mandarina, corazón de manzana",
}
})

MANO.update({
"arma_ficcion": {
 1: "espada láser=sable láser=sable de luz=lightsaber, Excalibur, Mjolnir=martillo de Thor, varita=varita mágica, varita de saúco, escudo del Capitán América=escudo, "
    "Dardo=Sting, batarang, pistola de rayos=pistola láser=bláster, Anillo Único? , Kamehameha? , Estrella de la Muerte, Infinity Gauntlet=guantelete del infinito=guantelete, "
    "garras de Lobezno=garras, telaraña de Spider-Man=lanzarredes, lazo de la verdad=lazo de Wonder Woman, tridente de Aquaman=tridente",
 2: "Stormbreaker=Rompetormentas, Andúril=Narsil, Glamdring, Orcrist, Hojalarga=Longclaw, Garra=Garra de Jon Nieve, Aguja=Needle, Lamento de Viuda, Guardajuramentos=Oathkeeper, Hielo=Ice, "
    "acero valyrio=daga de acero valyrio, daga de vidriagón=vidriagón=obsidiana, espada de Gryffindor, Espada de Godric Gryffindor, varita de Harry=varita de acebo, varita de Voldemort, "
    "bláster de Han Solo=DL-44, bláster E-11, ballesta de Chewbacca=bowcaster, Estrella de la Muerte (láser), arma del Mandaloriano=rifle de Mando, sable oscuro=Darksaber, espada láser doble, "
    "lanzallamas de los Cazafantasmas=mochila de protones=protones, Neuralizador=neuralizador de Men in Black, pistola de portales=portal gun, pistola de Rick=pistola de portales de Rick, "
    "Buster Sword=espada de Cloud=Espadón, Keyblade=llave espada, Espada Maestra=Master Sword, escudo hyliano, Boomerang de Link, arco de Link, "
    "Leviathan=hacha de Kratos=Hacha Leviatán, Espadas del Caos=Blades of Chaos, Gravity Gun=pistola de gravedad, BFG, Lancer, cuchilla oculta=hoja oculta=Assassin's Creed, "
    "Pokéball=pokeball? , sombrero de Kung Lao=sombrero cuchilla, Frostmourne=Agonía de Escarcha, Ashbringer=Crematoria, Zangetsu, Tessaiga=Colmillo de Acero, Samehada, Kusanagi, Rasengan? , "
    "báculo de Gandalf=bastón de Gandalf, Ojo de Agamotto, Lanza del Destino, Cetro de Loki, Teseracto? , Gema del Infinito? , Guanteletes de Iron Man=repulsores, traje de Iron Man? , "
    "anillo de Linterna Verde=anillo de poder, Kryptonita, lazo de Hestia, Boomerang de Capitán Boomerang? , paraguas del Pingüino, cartas del Joker? , flor de agua del Joker, "
    "flechas de Hawkeye=arco de Ojo de Halcón=arco de Hawkeye, Vibranium? , escudo de vibranium, garras de Black Panther, lanza de Okoye, Vibranium spear? , martillo de Thanos? , Corvus Glaive? , "
    "pistola de Judge Dredd=Lawgiver, Pip-Boy? , arma de Halo=rifle de asalto MA5, espada de energía de Halo=espada de energía, Needler=aguja de Halo, "
    "sable de Zorro=espada del Zorro, látigo de Indiana Jones=látigo, varita de Hermione, Escoba? , Vara de Moisés? , arco de Katniss=arco de Los juegos del hambre, "
    "Deathstalker? , Hoja del Destino? , Excalibur de Merlín? , Espada en la piedra, Tizona, Colada, Durandal, Gungnir, Leviatán, Kusanagi no Tsurugi, Gáe Bolg, Masamune, Muramasa",
 3: "Callandor, Ice (Stark)? , espada de Eddard Stark=Hielo, Gran Espada? , martillo de Robert Baratheon, Corazón Brillante=Lightbringer=Portadora de Luz, Hermana Oscura=Dark Sister, Fuegoscuro=Blackfyre, "
    "Andúril de Aragorn, Narsil de Isildur, espada de Bilbo? , Dardo de Frodo, cota de mithril? , hacha de Gimli, arco de Legolas, Grond (ariete), Anillo de Sauron? , "
    "Espada de Omens=Espada del Augurio, Thundercats=Espada del Augurio, Espada del Poder=Espada de Grayskull=He-Man, Espada de She-Ra, Báculo de Skeletor=báculo de Skeletor, "
    "pistola de Rick Deckard=bláster de Deckard, rifle de pulsos=M41A=Aliens, smartgun, lanzallamas M240, Gun of Destiny? , escopeta recortada de Mad Max? , "
    "Zabuza's sword=Kubikiribōchō, Ichigo's Zangetsu, Inuyasha's Tessaiga, Sesshomaru's Tenseiga=Tenseiga, Tokijin, Gunbai, Kunai? , Shuriken? , Rasengan, Chidori? , "
    "Dragon Slayer=Matadragones=espada de Guts, espada de Zoro=Wado Ichimonji=Enma, Kitetsu, Shusui, Gomu Gomu? , Kamehameha, Genkidama, Kienzan, Masenko, Final Flash, Galick Ho, "
    "Death Note=cuaderno de Death Note, Zanpakutō=zanpakuto, Dragon Ball? , Excalibur (Fate)=Excalibur de Saber, Gáe Bolg de Lancer, Ea=espada de Gilgamesh, "
    "Lanza de Longinus=Lanza de Longino=Evangelion, Gundam beam saber=sable de haz, Positron Rifle, "
    "rifle de Fallout=Fat Man, Mini-Nuke? , Blade of Olympus, Axe of Perun? , Keyblade de Sora, Gunblade=pistola sable de Squall=Lionheart, Masamune de Sephiroth, Ultima Weapon, "
    "Master Sword de Zelda, Biggoron Sword, Hookshot=gancho, Varita de Fuego, Varita de Hielo, Espada del Fuego Celestial? , Monado (Xenoblade)=Monado, Falchion, Ragnell, Tyrfing, Sol Katti, "
    "Energy Sword=espada de energía de Halo, Spartan Laser, Gravity Hammer=martillo gravitacional, Lancer de Gears of War, Gnasher, Hammerburst, Torque Bow, Hammer of Dawn=Martillo del Alba, "
    "Ray Gun=pistola de rayos de Call of Duty, Wunderwaffe, Thundergun, Raygun Mark II, Monkey Bomb=mono bomba, "
    "BFG 9000, Chainsaw de Doom, Super Shotgun, Plasma Rifle, Unmaker, Crucible=espada de Doom Slayer, "
    "Kraken (Borderlands)? , Bubble Gun? , Portal Gun de Portal, Gravity Gun de Half-Life, palanca de Gordon Freeman=palanca, "
    "Sombrero de Oddjob=sombrero de Oddjob, zapato con cuchilla de Rosa Klebb, Golden Gun=pistola de oro de Scaramanga, reloj láser de Bond=reloj de James Bond, Walther PPK? , Q (gadgets)? ",
 4: "espada Valyria de los Targaryen, Garra de Mormont=Longclaw de los Mormont, Lamento de Viuda de Joffrey, Guardajuramentos de Brienne, Corazón de León? , Veneno de corazón=Heartsbane, "
    "Puño de los Primeros Hombres? , Cuerno de Joramun? , Ojo de Sauron? , Vara de Saruman, Lanza de Gil-galad=Aeglos, Glaurung? , Ringil, Anglachel, Gurthang, Hadhafang, "
    "Hrunting, Nægling, Balmung=Gram, Hofud, Skofnung, Tyrfing, Joyeuse, Hauteclere, Curtana, Clarent, Carnwennan, Rhongomyniad, Arondight, Fragarach, Claíomh Solais, Caladbolg, Dyrnwyn, "
    "Kusanagi no Tsurugi, Totsuka no Tsurugi, Murasame, Kogarasumaru, Dojigiri, Honjo Masamune, Zulfiqar, Al-Battar, Joyeuse de Carlomagno, Tizona del Cid, Colada del Cid, "
    "Vajra, Sudarshana Chakra, Trishula, Pashupatastra, Brahmastra, Gandiva, Sharanga, Kaumodaki, Gada? , Ruyi Jingu Bang=bastón de Sun Wukong=bastón de Goku (Viaje al Oeste), "
    "Harpe de Perseo=hoz de Perseo, Égida, rayo de Zeus, tridente de Poseidón, bidente de Hades, caduceo de Hermes=caduceo, arco de Apolo, flechas de Eros=flechas de Cupido, "
    "cinturón de Hipólita, hacha de Paul Bunyan? , Mjölnir de la mitología, Gungnir de Odín, Gram de Sigurd, Laevateinn, Brisingamen? , "
    "Horn of Gondor=cuerno de Gondor, cota de malla de mithril, Phial of Galadriel=frasco de Galadriel, Palantir? , "
    "bastón de Dumbledore? , Piedra de la Resurrección? , Capa de Invisibilidad? , Giratiempo? , Gorro seleccionador? , "
    "blaster de Boba Fett, lanzallamas de Boba Fett, rifle EE-3, rifle de francotirador de Cassian? , bláster de Leia=bláster de la princesa Leia, sable de Ahsoka, sable de Kylo Ren=sable crossguard, "
    "sable de Darth Maul=sable doble, sable de Mace Windu=sable morado, sable de Yoda, sable de Luke=sable verde, sable de Darth Vader=sable rojo, sable de Obi-Wan, sable de Rey=sable amarillo",
 5: "Lucerna? , Kenning? , Wyrmslayer? , Ravenclaw diadema? , Hufflepuff copa? , Slytherin guardapelo? , Horrocrux? , "
    "Vorpal sword=espada vorpal, Jabberwocky? , Stormbringer=Portadora de Tormentas, Mournblade, Sting de Tolkien, Coldfire? , Cold Iron? , Thunderfury, Gorehowl, Shadowmourne, "
    "Sulfuras, Atiesh, Doomhammer, Fang of the Mystic? , Kingsfall, Mournblade? , Ebony Blade=Hoja de Ébano, Mehrunes' Razor=Navaja de Mehrunes, Chillrend, Dawnbreaker=Rompealbas, Wabbajack, "
    "Volendrung, Auriel's Bow=arco de Auriel, Dragonbane, Blade of Woe, Mace of Molag Bal, Sanguine Rose, Masque of Clavicus Vile? , "
    "Keyblade Oblivion, Kingdom Key, Soul Edge, Soul Calibur, Nightmare's sword? , Rebellion (Devil May Cry)=Rebellion, Yamato, Ebony & Ivory=Ebony e Ivory, Beowulf (DMC)? , Alastor (DMC)? , "
    "Leviathan Axe, Blades of Exile, Draupnir Spear=lanza de Draupnir, Mjölnir de God of War, Gungnir de God of War, Bow of Apollo? , Claws of Hades, "
    "Riptide=Contracorriente=bolígrafo de Percy Jackson, Anaklusmos, escudo de Annabeth? , gorra de invisibilidad de Annabeth, Backbiter, "
    "Shardblade=hoja esquirlada, Syl, Patterns? , Oathbringer, Nightblood=Sangrenocturna, Sun Sword? , Shardplate=armadura esquirlada, "
    "Phaser=fáser, Tricorder? , Bat'leth=bat'leth klingon, Torpedo de fotones=torpedo fotónico, Disruptor, Lightning gun, Unreal Flak Cannon=flak cannon, Redeemer"
},
"pais_b": {
 1: "Brasil, Bélgica=Belgica, Bolivia, Colombia, Cuba, Bulgaria, Albania, Arabia Saudí=Arabia Saudita, Libia, Líbano, Bangladés=Bangladesh, Bahamas, Bielorrusia=Belarús, Bosnia=Bosnia y Herzegovina, Zimbabue=Zimbabwe",
 2: "Barbados, Belice, Benín, Bután, Botsuana=Botswana, Burkina Faso, Burundi, Baréin=Bahréin=Bahrein, Brunéi=Brunei, Birmania=Myanmar, Camboya, Cabo Verde, Gabón, Gambia, Liberia, "
    "Mozambique, Namibia, Serbia, Zambia, Yibuti=Djibouti, Emiratos Árabes Unidos=Emiratos=EAU, Antigua y Barbuda, Kiribati, Uzbekistán, Azerbaiyán, Trinidad y Tobago, Guinea-Bisáu=Guinea Bissau=Guinea-Bissau",
 3: "Bosnia-Herzegovina, República de Bielorrusia, Estado Plurinacional de Bolivia, Reino de Bélgica, República Federativa de Brasil, Reino de Bután, Reino de Baréin, Commonwealth de las Bahamas, "
    "Burma, Bechuanalandia? , Bohemia, Baviera? , Babilonia, Bizancio=Imperio bizantino, Biafra, Bophuthatswana, Borneo? , Bermudas, Bonaire, Bouvet? , Barbuda, Tobago, "
    "Colombia Británica? , Territorio Británico del Océano Índico, Islas Vírgenes Británicas, Bielorrusia Soviética? , Burkina, República Centroafricana? , Basutolandia? , Birmania (antiguo)",
}
})
MANO["deporte_red"] = {
 1: "tenis, voleibol=voley=vóley, pádel=padel, bádminton, ping-pong=tenis de mesa, fútbol=futbol (portería), baloncesto=basket=básquet, balonmano, waterpolo, hockey, vóley playa=voleibol de playa",
 2: "fútbol sala=futsal, hockey sobre hielo, hockey hierba, hockey patines=hockey sobre patines, netball, squash? , frontenis? , pickleball, tenis playa=beach tennis, futvóley=futevóley=footvolley, "
    "sepak takraw=sepaktakraw, voleibol sentado, floorball, unihockey, lacrosse, pesca=pesca con red? , korfball, fútbol playa, rugby? , golf (red de prácticas)? , "
    "padbol, teqball, minivoley? , tenis en silla de ruedas, bádminton de playa? , spikeball=roundnet, crossminton? , speed badminton? , "
    "ringo? , kin-ball? , goalball, fútbol gaélico? , hurling? , camogie? , bandy, ringette, polo acuático=waterpolo, quidditch=quidditch (aros)? ",
 3: "pelota mano? , frontón? , trinquete? , xare, pala corta? , paleta argentina? , cesta punta? , jai alai? , "
    "real tennis=tenis real, jeu de paume=juego de pelota, racquetball? , platform tennis, paddle tennis, touchtennis? , padel tenis, soft tenis=soft tennis, tenis de mesa adaptado, "
    "voleibol de nieve=snow volley, voleibol en silla? , bossaball, footbag? , jianzi? , chinlone? , kemari? , "
    "hockey subacuático=octopush, rugby subacuático, canoa polo=kayak polo, polo? , hockey bajo techo, hockey en línea, rink hockey, hockey de mesa? , "
    "trampolín (red de seguridad)? , gimnasia (red)? , trapecio volante (red)? , circo (red)? , salto con pértiga (colchoneta)? , "
    "pesca de altura? , caza con redes? , mariposas (cazar)? , beisbol (red de bateo)? , críquet (red de prácticas)? , "
    "slamball? , wallyball, newcomb ball=newcomb, kronum? , fistball=faustball, fußball? , "
    "gol (portería) en general? , netball de playa? , fast5 netball, korfbal de playa, beach handball=balonmano playa, beach soccer=fútbol playa"
}
MANO.update({
"forma_borracho": {
 1: "borracho=borrachos=borracha=un borracho=ir borracho, pedo=ir pedo=llevar un pedo=pedete, ciego=ciega=ir ciego, piripi, tajado=tajada=llevar una tajada, pedal=llevar un pedal, mamado=mamao, bolinga, trompa=llevar una trompa, cocido=cocío, achispado, contento=contentillo, ebrio, beodo, colocado=colocao",
 2: "borrachera, cogorza=llevar una cogorza, melopea, moña=llevar una moña=coger una mona=dormir la mona, tablón=llevar un tablón, curda, merluza=coger una merluza, tranca=llevar una tranca, castaña=castañazo, toña, pítima, torrija, embriagado, bebido, alegre, entonado, chispa=chispado, puesto=ir puesto, como una cuba=borracho como una cuba=cuba, hasta arriba, hasta las cejas, hasta el culo, perjudicado, tocado, fino=ir fino=finísimo, pasado, pasado de rosca, alcohólico, borrachín, borrachuzo, borrachón, borracho perdido, pedo perdido, ciego perdido, ciegazo, mierda=ir mierda=llevar una mierda, colocón, pea, embriaguez, intoxicación etílica, con el puntillo=puntillo=puntito=con el puntito=con el punto, cargado=ir cargado, bebedor, esponja, mamadísimo, pedísimo, cieguísimo, tajadísimo, happy=jápi, chisposo, doblado=doblao, reventado, petado=petao, KO=k.o.=noqueado",
 3: "dipsómano, temulento, calamocano, ajumado=ajumao, azumbrado, alumbrado, chispo, ebrioso, pellejo, odre, zaque, cuero=hecho un cuero, jumera, juma, zorra=coger una zorra, turca, papalina, mamada=llevar una mamada, a medios pelos, entre dos luces, catavinos, borrachísimo, alcoholizado, empinar el codo, beber como un cosaco, más borracho que una cuba, alegrillo, achispadillo, destrozado, en coma etílico=coma etílico, intoxicado, beodez, ebriedad, curda perdida, tajá, ahumado, mareado, abrazafarolas, borracho como un piojo, hasta las trancas, viendo doble, a cuatro patas",
 4: "tomado, curado, prendido, picado, rascado, bolo, jalado, bien pedo, jumo, enfiestado, briago, chupado, bebío, ciegao, tomadito, picadito, alegrito, contentito",
 5: "drunk, wasted, tipsy, hammered, smashed, plastered, borratxo, mozkortuta, mozkor, bébedo, bêbado, ivre, betrunken, ubriaco, borracho como una cuba de vino, beodo perdido, borrachales, con más alcohol que sangre, hablando con las farolas"
},
"se_enchufa": {
 1: "televisión=tele=televisor=la tele, móvil=el móvil=teléfono móvil, cargador=cargador del móvil, ordenador=el ordenador=pc, portátil, lavadora, nevera=frigorífico=frigo, microondas, secador=secador de pelo, plancha, lámpara, tostadora, aspiradora, horno, cafetera, lavavajillas=lavaplatos, ventilador, estufa=radiador",
 2: "router=wifi=módem, impresora, consola=playstation=play=xbox=nintendo switch=switch=wii, batidora, licuadora, exprimidor, plancha de pelo=planchas=alisador=plancha del pelo, rizador=tenacillas, maquinilla de afeitar=afeitadora=maquinilla, cortapelos=máquina de cortar el pelo, cepillo de dientes eléctrico=cepillo eléctrico, radio, altavoz=altavoces, equipo de música=minicadena, tablet=tableta=ipad, monitor=pantalla, regleta=alargador=ladrón, flexo, lámpara de pie, aire acondicionado=aire=split, calefactor, deshumidificador, humidificador, purificador de aire=purificador, freidora=freidora de aire=airfryer, thermomix=robot de cocina, hervidor=hervidor de agua=tetera eléctrica, sandwichera, gofrera, olla eléctrica=olla programable, vitrocerámica=vitro, placa de inducción=inducción, campana extractora=campana, congelador, secadora, coche eléctrico, patinete eléctrico=patinete, bici eléctrica=bicicleta eléctrica, taladro, luces de navidad=árbol de navidad, proyector, reproductor de dvd=dvd, decodificador, nespresso, manta eléctrica, auriculares=cascos, radio despertador=despertador, termo eléctrico=termo, caldera, pecera=acuario, ambientador eléctrico=ambientador, antimosquitos=enchufe antimosquitos, robot aspirador=roomba, vaporeta, máquina de coser, depiladora, picadora, amasadora, guitarra eléctrica, amplificador, teclado=piano eléctrico, ratón, pendrive=usb, disco duro externo=disco duro, cable, mando=mando de la consola, cámara de fotos, smartwatch=reloj inteligente, teléfono fijo=teléfono, ordenador de sobremesa",
 3: "yogurtera, máquina de helados=heladera, máquina de palomitas=palomitero, fondue eléctrica, crepera, grill=plancha de asar=parrilla eléctrica, raclette, sintetizador, micrófono, mesa de mezclas, bajo eléctrico, destructora de papel=destructora, plastificadora, escáner, fotocopiadora, fax, alarma, cámara de vigilancia, vigilabebés=intercomunicador=monitor de bebé, difusor de aromas=difusor, lámpara de sal, tira led=luces led, nevera portátil, ventilador de techo, toallero eléctrico, sierra eléctrica=sierra de calar=caladora, radial=amoladora, lijadora, soldador, pistola de silicona, pistola de calor, compresor, hidrolimpiadora=karcher, cortacésped eléctrico=cortacésped, desbrozadora, soplador de hojas=soplador, motosierra eléctrica, calentador de cera, abrelatas eléctrico, cuchillo eléctrico, molinillo de café=molinillo, envasadora al vacío=envasadora, deshidratador, panificadora, arrocera, vaporera, olla de cocción lenta=slow cooker, chocolatera, fuente de chocolate, dispensador de agua, máquina de hielo, vinoteca, karaoke, máquina recreativa, pinball, cargador de coche eléctrico=wallbox=punto de recarga, servidor, nas, torre, webcam, chromecast=fire stick, apple tv, barra de sonido, home cinema, tocadiscos, radiocasete=casete, ventilador de pie, plancha de vapor=centro de planchado, sacaleches, nebulizador, cama articulada, silla de ruedas eléctrica, bomba de agua, depuradora=depuradora de piscina, arcón congelador, máquina de vending=máquina expendedora, calentador de agua=calentador, brasero eléctrico=brasero, radiador de aceite, bomba de calor",
 4: "concentrador de oxígeno, cpap, mascarilla led, cepillo alisador, moldeador de pelo=moldeador, irrigador dental=irrigador, recortadora=recortadora de barba, luz pulsada, masajeador=pistola de masaje, almohadilla eléctrica=esterilla eléctrica, calientapiés, enfriador evaporativo, aerotermia, convector, termoventilador, emisor térmico, ionizador, extractor de zumo, máquina de pasta, cortafiambres, batidora de vaso, batidora de varillas, horno de pizza, horno de sobremesa, hornillo eléctrico, cocina de inducción portátil, máquina de algodón de azúcar, tirador de cerveza, enfriador de vino, impresora 3d, plotter, repetidor wifi=extensor wifi=plc, switch de red, lector de tarjetas, hub usb, cargador inalámbrico, power bank=batería externa, cargador de pilas, cargador de portátil, pedal de efectos, piano digital, órgano eléctrico, batería electrónica, theremín, ecualizador, sai, generador, placa solar, frigobar=minibar, fuente para gatos=fuente para mascotas, comedero automático, arenero automático, incubadora, calefactor de acuario, filtro de acuario, oxigenador, bomba de aire, hinchador eléctrico, secador de manos, secazapatos, quitapelusas eléctrico, afilador eléctrico, cepillo de limpieza facial",
 5: "un enchufado=enchufado=enchufar a alguien, enchufe, clavija, adaptador de enchufe=adaptador, transformador, cable alargador, cable hdmi, cable usb, cable de red=ethernet, jack, letrero luminoso=neón, bola de discoteca, máquina de humo, láser de fiesta, foco, flash de estudio, lámpara de lava, belén con luces, terrario, aspirador de mano, escoba eléctrica, fregona eléctrica=mopa eléctrica, cortadora de fiambre, carro de golf, carretilla eléctrica, grúa, ascensor, escalera mecánica, cinta de correr, bicicleta estática, elíptica, máquina de remo, electroestimulador, tensiómetro, ecógrafo, nevera de hospital, tren eléctrico, scalextric, robot de juguete"
},
"grupo_espanol": {
 1: "La Oreja de Van Gogh=Oreja de Van Gogh, Estopa, Mecano, Amaral, El Canto del Loco=Canto del Loco, Héroes del Silencio, Hombres G, Los Secretos, Café Quijano, Jarabe de Palo, Pereza, Fito y Fitipaldis=Fito=Fitipaldis, Extremoduro, Marea, Vetusta Morla, Love of Lesbian, Taburete, Izal, Dvicio",
 2: "Sidonie, Lori Meyers, Supersubmarina, Dorian, Los Planetas, Nacha Pop, Radio Futura, Duncan Dhu, Los Rodríguez, Loquillo y los Trogloditas=Loquillo, Siniestro Total, Barón Rojo, Obús, Medina Azahara, Triana, Los Chunguitos, Los Chichos, Las Grecas, Azúcar Moreno, Camela, Celtas Cortos, Mägo de Oz=Mago de Oz, Platero y Tú, Reincidentes, Ska-P=Ska P, La Polla Records=La Polla, Kortatu, Berri Txarrak, Los Suaves, Leño, Burning, Tequila, Gabinete Caligari, Alaska y Dinarama=Dinarama, Fangoria, Parálisis Permanente, La Unión, OBK, Presuntos Implicados, Revólver, M-Clan, Despistaos, Maldita Nerea, Sôber=Sober, Sexy Sadie, Dover, La Habitación Roja, Second, Viva Suecia, Arde Bogotá, Carolina Durante, Los Punsetes, Delaporte, Shinova, Los del Río, Las Ketchup, Chambao, Ketama, Pata Negra, Navajita Plateá, Los Delinqüentes, Melón Diesel, Los Manolos, Siempre Así, Andy y Lucas=Andy & Lucas, Efecto Mariposa, Mojinos Escozíos, Seguridad Social, Locomía, Ella Baila Sola, La Casa Azul, Pignoise, Auryn, Sweet California, Lérica, Marlon, Mocedades, Los Bravos, Los Brincos, Los Pekenikes, Fórmula V, Los Diablos, Los Mustang, Los Sirex=Los Sírex, Los Módulos, Los Puntos, Jarcha, Aguaviva, Cupido, Barricada, Soziedad Alkoholika, El Último de la Fila, Los Ronaldos, Danza Invisible, Los Nikis, Ojete Calor, Miss Caffeina, Varry Brava, La Pegatina, Txarango, Manel, Els Pets, Sopa de Cabra, Sau, Macaco, Ojos de Brujo, Amparanoia, Fuel Fandango, Los Zigarros, Morgan, Siloé, Veintiuno, Ginebras, Hinds",
 3: "Triángulo de Amor Bizarro, Biznaga, Los Nastys, Mourn, Belako, Cariño, Full, Rufus T. Firefly, León Benavente, Niños Mutantes, Sex Museum, Los Enemigos, Ilegales=Los Ilegales, Los Coyotes, Hora Zulú, Narco, Def Con Dos, Violadores del Verso=Doble V, SFDK, Falsalarma, La Excepción, Los Rápidos, Los Burros, Los Limones, Esclarecidos, Décima Víctima, Kaka de Luxe, Paraíso, Glutamato Ye-Yé, Aviador Dro, Zombies=Los Zombies, Objetivo Birmania, La Mode, Ciudad Jardín, Los Pistones, Mermelada, Asfalto, Topo, Coz, Ñu, Smash, Imán Califato Independiente, Lone Star, Los Canarios, Doctor Deseo, La Fuga, Porretas, Boikot, Su Ta Gar, Lendakaris Muertos, Gatillazo, Los Muertos de Cristo, Warcry, Saratoga, Avalanch, Tierra Santa, Ángeles del Infierno, Lujuria, Oques Grasses, Lax'n'Busto, Obrint Pas, Doctor Prats, Buhos, Els Catarres, Zoo, La Raíz, Green Valley, Bombai, Gatibu, Esne Beltza, Ken Zazpi, Itoiz, Oskorri, Muchachito Bombo Infierno, Mártires del Compás, Las Niñas, Papá Levante, Las Supremas de Móstoles, Alcalá Norte, Hamlet, El Columpio Asesino, Standstill, Nudozurdo, Pony Bravo, Sexy Zebras, Rulo y la Contrabanda, Los Chikos del Maíz, Australian Blonde, Los Piratas, Elefantes, Ecos del Rocío, Los Romeros de la Puebla, Los Payos, Los Amaya, Los Marismeños",
 4: "Derribos Arias, Golpes Bajos, Vainica Doble, El Niño Gusano, Los Fresones Rebeldes, Banzai, Panzer, Sangre Azul, Granada, Bloque, Cai, Alameda, Guadalquivir, Iceberg, Fusioon, Máquina, Los Salvajes, Los Relámpagos, Los Gatos Negros, Los Ángeles, Los Botines, Micky y los Tonys, Los Mitos, Nuestro Pequeño Mundo, Cánovas Rodrigo Adolfo y Guzmán, Los Pecos, Tennessee, Los Toreros Muertos, Los Rebeldes, Los Deltonos, Los Romeos, La Guardia, Los Inhumanos, Orquesta Mondragón, Cómplices, Doble Pletina, Family, Le Mans, La Buena Vida, Los Flechazos, Aerolíneas Federales, Hidrogenesse, Klaus & Kinski=Klaus y Kinski, Single, Grupo de Expertos Sol y Nieve, Corizonas, Lagartija Nick, Sr. Chinarro, Manta Ray, Polar, Maga, Tachenko, Templeton, Cooper, Mercromina, Undershakers, La Costa Brava, Linda Guilala, Pájaro Jack, Exnovios, Hola a todo el mundo, Los Ganglios, Novedades Carminha, Grises, Perro, Juventud Juché, Melenas, Aiko el Grupo, Confeti de Odio",
 5: "Za!, Tulsa, Ellos, Los Estanques, Cápsula, Mujeres, Rata Negra, Ultraligera, Habeas Corpus, Koma, Angelus Apatrida, Avulsed, Machetazo, Wormed, Dikers, Melocos, Calima, Las Migas, Los Evangelistas, Vita Imana, Kokoshca, Pantocrator, Viva Belgrado, Toundra, Exquirla, Jardín de la Croix, Cala Vento, Lisasinson, Axolotes Mexicanos, Repion, Ladilla Rusa, Hickeys, Derby Motoreta's Burrito Kachimba=Derby Motoreta, Quentin Gas & Los Zíngaros, Los Hermanos Cubero, Califato ¾=Califato 3/4, Triana Pura, Raya Real, Los Rebujitos, Los Sabandeños, Mestisay, Taburiente, Los Gofiones, Milladoiro, Luar na Lubre, Berrogüetto"
},
"personaje_dibujos": {
 1: "Mickey Mouse=Mickey=ratón Mickey, Bob Esponja, Homer Simpson=Homer, Bart Simpson=Bart, Pato Donald=Donald, Goofy, Bugs Bunny, Pikachu, Doraemon, Shin Chan=Shin-chan=Shinchan, Pocoyó, Peppa Pig=Peppa, Scooby-Doo=Scooby Doo=Scooby, Pantera Rosa=la Pantera Rosa, Tom, Jerry, Piolín, Pluto, Popeye, Heidi, Goku=Son Goku",
 2: "Minnie=Minnie Mouse, Daisy, Pato Lucas, Correcaminos, Coyote=Wile E. Coyote, Silvestre, Porky, Taz=Demonio de Tasmania, Speedy González, Pepe Le Pew, Marvin el Marciano, Elmer, Lola Bunny, Patricio=Patricio Estrella, Calamardo, Don Cangrejo, Arenita, Plankton, Gary, Lisa Simpson=Lisa, Marge Simpson=Marge, Maggie Simpson=Maggie, Señor Burns=Mr. Burns, Ned Flanders=Flanders, Krusty, Milhouse, Moe, Apu, Peter Griffin, Stewie, Cartman, Kenny, Rick, Morty, Pedro Picapiedra=Fred Flintstone, Pablo Mármol, Vilma, Oso Yogui=Yogui, Bubu, Don Gato, Pierre Nodoyuna, Patán, Pitufo=pitufos, Papá Pitufo, Pitufina, Gargamel, Vicky el Vikingo=Vicky, Marco, David el Gnomo, Willy Fog, D'Artacán, Mortadelo, Filemón, Vegeta, Gohan, Krilin, Piccolo, Freezer, Bulma, Naruto, Sasuke, Luffy, Oliver Atom=Oliver, Benji Price=Benji, Mazinger Z=Mazinger, Sailor Moon, Ash Ketchum=Ash, Nobita, Shizuka, Gigante, Suneo, Dora la Exploradora=Dora, Botas, Caillou, Pingu, Bluey, Bingo, Chase, Marshall, Skye, Ladybug, Cat Noir, Ben 10, Johnny Bravo, Dexter, Phineas, Ferb, Perry el ornitorrinco=Perry, Doofenshmirtz, Garfield, Snoopy, Charlie Brown, Pájaro Loco=Woody Woodpecker, Betty Boop, Gato Félix=Félix, Casper, Inspector Gadget=Gadget, Tintín, Astérix, Obélix, Simba, Timón, Pumba, Aladdín, Genio, Ariel, Cenicienta, Blancanieves, Bella, Bestia, Mulán, Peter Pan, Campanilla, Capitán Garfio=Garfio, Pinocho, Pepito Grillo, Dumbo, Bambi, Winnie the Pooh=Winnie, Stitch, Elsa, Olaf, Woody, Buzz Lightyear=Buzz, Rayo McQueen, Nemo, Dory, Sulley, Mike Wazowski, Shrek, Asno, Fiona, Gato con Botas, Minions=Minion, Gru, Scrat, Fry, Bender, Leela, Masha, Bob el Constructor, Barbapapá, Calimero, Abeja Maya=Maya",
 3: "Daffy=Daffy Duck, Gallo Claudio, Sam Bigotes, Abuelita, Buster Bunny, Babs Bunny, Plucky, Elmyra, Yakko, Wakko, Dot, Pinky, Cerebro, Freakazoid, Ren, Stimpy, Rocko, CatDog, Eliza Thornberry, Doug, Ed, Edd, Eddy, Billy, Mandy, Puro Hueso, Coraje=Coraje el perro cobarde, Burbuja, Pétalo, Cactus, Mojo Jojo, Finn, Jake, Princesa Chicle, Gumball, Darwin, Mordecai, Rigby, Dipper, Mabel, Bill Cipher, Aang, Katara, Zuko, Sokka, Toph, Danny Phantom, Timmy Turner, Cosmo, Wanda, Jimmy Neutron, Arnold, Helga, Tommy Pickles, Angelica, Kim Possible, Steven Universe, Stan, Kyle, Butters, Brian Griffin, Lois Griffin, Meg Griffin, Chris Griffin, Quagmire, Stan Smith, Roger, Bojack, Zoidberg, Profesor Farnsworth, Nibbler, Beavis, Butt-Head, Daria, Shaggy, Velma, Daphne, Fred Jones, Scrappy-Doo, Betty Mármol, Pebbles, Bam-Bam, Dino, Súper Sónico, Tiro Loco McGraw, Leoncio, Tristón, Pixie, Dixie, Maguila Gorila, Hormiga Atómica, Pato Darkwing, Tío Gilito, Hugo Paco y Luis, Chip y Chop=Chip=Chop, Clarabella, Horacio, Pata Daisy, Pete=Pedro el Malo, Pitufo Gruñón, Pitufo Fortachón, Pitufo Filósofo, Azrael, Rigodón, Tico, Romy, Nils Holgersson=Nils, Ulises, Nono, Koji Kabuto, Doctor Infierno, Barón Ashler, He-Man, Skeletor, She-Ra, Orko, Leono=Lion-O, Mumm-Ra, Leonardo, Donatello, Miguel Ángel=Michelangelo, Rafael, Splinter, Shredder, April O'Neil, Sonic, Tails, Knuckles, Robotnik, Mario, Luigi, Arale, Ranma, Lupin=Lupin III, Detective Conan=Conan, Inuyasha, Sakura, Hamtaro, Agumon, Mark Lenders, Tom Misaki, Seiya, Shiryu, Hyoga, Shun, Ikki, Chicho Terremoto, Nami, Zoro, Sanji, Chopper, Kakashi, Hinata, Itachi, Ichigo, Tanjiro, Nezuko, Eren Jaeger=Eren, Light Yagami, L, Edward Elric, Totoro, Chihiro, Ponyo, Kiki, Haku, Sin Cara, Misty, Brock, Meowth, Jessie, James, Charmander, Nené, Masao, Kazama, Misae, Hiroshi, Himawari, Nevado, George Pig=George, Papá Pig, Mamá Pig, Pato, Elly, Loula, Diego, Swiper, Ryder, Rubble, Rocky, Zuma, Everest, Candace, Isabella, Baljeet, Buford, Rufus, Odie, Linus, Lucy, Woodstock, Milú, Capitán Haddock, Hernández y Fernández, Idéfix, Panorámix, Lucky Luke, Rantanplán, Sam el bombero, Thomas, el Oso de Masha, Pedro el cabrero, Clara, Niebla, Abuelito, Pedrito, Mufasa, Scar, Nala, Rafiki, Zazú, Jafar, Abu, Iago, Jasmín, Sebastián, Flounder, Úrsula, Lumière, Din Don, Gastón, Mushu, Pocahontas, Hércules, Hades, Tarzán, Jane, Wendy, Geppetto, Tambor, Flor, Tigger, Piglet, Ígor, Lilo, Anna, Kristoff, Sven, Rapunzel, Flynn Rider, Vaiana=Moana, Maui, Mirabel, Bruno, Mate, Marlin, Wall-E, Eva, Remy, Carl Fredricksen, Russell, Mr. Increíble=Señor Increíble, Elastigirl, Edna Moda, Lord Farquaad, Po, Tigresa, Maestro Shifu, Alex el león, Marty, Gloria, Melman, Rey Julien, Skipper, Kowalski, Rico, Cabo, Kevin, Stuart, Agnes, Manny, Sid, Hipo, Desdentao, Spirit, Tadeo Jones, Mafalda, Marsupilami, Zipi, Zape, Pumuky, Super Ted, Bernard, Cálico Electrónico, Juanito Jones, Las tres mellizas, Candy Candy=Candy",
 4: "Spike, Tyke, Droopy, Barney Gumble, Smithers, Wiggum=Jefe Wiggum, Ralph Wiggum, Nelson, Selma, Patty, Abe Simpson=Abuelo Simpson, Bob Patiño, Martin Prince, Otto, Willie, Edna Krabappel, Skinner, Lenny, Carl, Comic Book Guy, Hans Topo, Mr. Garrison, Chef, Randy Marsh, Token, Wendy Testaburger, Señor Mojón, Cleveland, Joe Swanson, Herbert, Hayley, Steve Smith, Klaus, Francine, Amy Wong, Hermes, Kif, Zapp Brannigan, Gonzo?, Lumpy Space Princess, Marceline, BMO, Rey Hielo, Rey Helado, Mentita, Lady Arcoíris, Anais, Richard, Penny, Benson, Skips, Musculoso, Papaleta, Grenda, Soos, Wendy Corduroy, Tío Stan, Pacifica, Iroh, Azula, Appa, Momo, Korra, Sam Manson, Tucker, Vlad Plasmius, Cosmo y Wanda, Vicky la niñera, Crocker, Goddard, Carl Wheezer, Sheen, Cindy Vortex, Gerald, Phoebe, Abuelo Phil, Chuckie, Phil y Lil, Carlitos, Susie, Shego, Ron Imparable, Dr. Drakken, Granate, Amatista, Perla, Peridot, Lapislázuli, Connie, Jenny XJ-9, Juniper Lee, Chowder, Flapjack, Kick Buttowski, Brandy, Mr. Whiskers, Fanboy, Chum Chum, Zim, Gir, Dib, Sandy Cheeks, Larry la langosta, Señora Puff, Perla Cangrejo, Holandés Errante, Sirenoman, Chico Percebe, Pescado Buñuelo, Pinky Pie, Twilight Sparkle, Rainbow Dash, Fluttershy, Applejack, Rarity, Spike el dragón, Fievel, Tito, Rainbow Brite, Strawberry Shortcake=Tarta de Fresa, Ositos Amorosos, Snorkels, Osos Gummi, Gusiluz?, Mr. Magoo, Andy Panda, Baloo, Mowgli, Bagheera, Shere Khan, Kaa, Rey Louie, Robin Hood, Pequeño Juan, Príncipe Juan, Merlín, Madame Mim, Arturo, Basil, Ratigan, Dodger, Bernardo, Bianca, Tod, Toby, Duquesa, O'Malley, Marie, Berlioz, Toulouse, Golfo, Reina, Pongo, Perdita, Cruella de Vil, Maléfica, Aurora, Felipe, Flora Fauna y Primavera, Yzma, Kronk, Kuzco, Pacha, Esmeralda, Quasimodo, Frollo, Febo, Meg, Phil, Pena, Pánico, Jim Hawkins, Milo, Kida, Nani, Jumba, Pleakley, Lightning, Bolt, Mittens, Rhino, Tiana, Naveen, Facilier, Ralph, Vanellope, Baymax, Hiro, Judy Hopps, Nick Wilde, Flash el perezoso, Raya, Sisu, Asha, Ernesto de la Cruz, Miguel, Héctor, Dante, Alegría, Tristeza, Furia, Miedo, Asco, Ansiedad, Bing Bong, Joe Gardner, Luca, Alberto, Mei, Ember, Wade, Coco, Fígaro, Cleo, Jiminy, Lentejuela, Robin, Bruno Madrigal",
 5: "Sylvester Junior, Pato Plucky, Hamton, Montana Max, Gogo Dodo, Fifi La Fume, Mindy, Hello Nurse, Ralph Guardia, Slappy, Skippy, Chicken Boo, Rita y Runt, Minerva Mink, Buttons, Dexter y Dee Dee, Mandark, Monkey, Comandante Cool, Princesa Morbucks, Sedusa, Profesor Utonio, Mojo, Bobobo, Don Patch, Gon, Killua, Kurapika, Hisoka, Saitama, Genos, Tanjiro Kamado, Inosuke, Zenitsu, Rengoku, Gojo, Itadori, Megumi, Nobara, Sukuna, Denji, Makima, Power, Anya, Loid, Yor, Deku, Bakugo, Todoroki, All Might, Levi, Mikasa, Armin, Senku, Kaneki, Ryuk, Misa, Spike Spiegel, Faye, Vash, Lain, Shinji Ikari, Rei Ayanami, Asuka, Kenshiro, Kenshin, Yugi, Joey Wheeler, Kaiba, Jotaro, Dio, Giorno, Usagi, Chibiusa, Tuxedo Mask, Luna, Artemis, Mamoru, Rei Hino, Ami Mizuno, Makoto, Minako, Taichi, Matt, Gabumon, Patamon, Tentomon, Ryo-Ohki, Ranma Saotome, Akane, Ryoga, P-chan, Happosai, Gatomon, Majin Boo=Majin Buu=Buu, Célula=Cell, Trunks, Goten, Chi-Chi, Yamcha, Ten Shin Han, Chaoz, Maestro Roshi, Oolong, Puar, Bills=Beerus, Whis, Broly, Jiren, Pan, Videl, Míster Satán, Androide 18, Androide 17, Shenron, Kame Sennin, Pilaf, Mai, Shu, Dr. Maki Gero, Uranai Baba, Kaiosama, Dende, Mr. Popo, Kami-sama, Zeno, Gogeta, Vegito, Black Goku, Zamasu, Hit, Toppo, Cabba, Caulifla, Kale, Bardock, Raditz, Nappa, Zarbon, Dodoria, Ginyu, Cooler, Janemba, Bojack el pirata, Garlic Jr., Baby, Super 17, Omega Shenron, Giru, Uub"
},
"insecto": {
 1: "mosca=moscas, mosquito=mosquitos, hormiga=hormigas, abeja=abejas, avispa=avispas, cucaracha=cucarachas, mariposa=mariposas, escarabajo=escarabajos, saltamontes, grillo=grillos, mariquita=mariquitas, libélula=libélulas, polilla=polillas, pulga=pulgas, piojo=piojos, chinche=chinches",
 2: "cigarra=chicharra, luciérnaga, mantis=mantis religiosa=santateresa, abejorro, termita=termitas, tábano, avispón=avispa asiática=avispón asiático, escarabajo pelotero=pelotero, ciervo volante, gusano de seda, oruga, carcoma, gorgojo, pulgón, tijereta, zapatero, langosta, mosca de la fruta=drosophila, moscardón, mosca tsé-tsé=tsetsé, mosquito tigre, efímera, insecto palo=palo, insecto hoja, escarabajo rinoceronte, escarabajo hércules, pececillo de plata=lepisma, chinche de cama, mariposa monarca, mariposa de la col, vaquita de San Antonio=vaquita, hormiga roja, hormiga voladora, abeja reina, zángano, procesionaria=oruga procesionaria, escarabajo de la patata=dorífora, escarabajo sagrado=escarabajo egipcio, mosca blanca, grillo topo=grillotopo=alacrán cebollero, cochinilla, ladilla, larva, crisálida, gusano, mosca cojonera, mariposa nocturna, caballito del diablo, mosquito anopheles=anofeles, mosca verde, moscarda, cucaracha americana, cucaracha alemana, hormiga león, hormiga bala, hormiga argentina, picudo rojo, chinche verde, esfinge de la calavera, cantárida, gusano de la harina=tenebrio, polilla de la ropa, escarabajo goliat, escarabajo titán",
 3: "trips, jején, mosca negra, vinchuca=chinche asesina=chipo, chinche de agua, notonecta, girino=escribano de agua, ditisco=escarabajo buceador, gorgojo del arroz, polilla de la harina, polilla de la cera, polilla gitana, mariposa pavo real=pavón, macaón, mariposa apolo=apolo, isabelina=mariposa isabelina, morpho=morpho azul=mariposa morpho, mariposa búho, mariposa atlas=polilla atlas, mariposa de seda, polilla luna, esfinge colibrí, escarabajo bombardero, escarabajo tigre, escarabajo joya, cetonia, carábido, estafilino, aceitera, abeja carpintera, abeja melífera, avispa papelera, avispa de las agallas, avispa parasitoide, avispa cazaarañas=avispa caza arañas, avispón gigante=avispa mandarina, abeja asesina=abeja africanizada, hormiga legionaria, hormiga cortadora de hojas=hormiga cortadora, hormiga carpintera, hormiga de fuego, hormiga tejedora, hormiga mielera, termita reina, cucaracha de Madagascar=cucaracha silbadora, cucaracha oriental, mantis orquídea, mantis flor, fásmido, langosta del desierto, chapulín, frigánea, mosca escorpión, crisopa, sírfido=mosca de las flores, típula=mosquito gigante, mosca de los establos, mosca del mediterráneo, mosca del olivo=mosca de la aceituna, pulgón lanígero, cochinilla algodonosa, psila, chicharrita, membrácido, cigarra periódica, chinche apestosa, mosca de la carne, mosca azul, mosca doméstica, mosquito común=culex, aedes=mosquito aedes, pulga del gato, pulga del perro, piojo de la cabeza, piojo del cuerpo, pulga de la arena=nigua, barrenillo, escarabajo de la corteza, escarabajo longicornio=longicornio, gusano blanco, gusano de alambre, gusano de la fruta, polilla del racimo, minador, escarabajo del aceite, abejorro común, abeja albañil, saltamontes verde, grillo campestre, cigarrón, plecóptero, cucaracha rubia",
 4: "coleóptero=coleópteros, lepidóptero=lepidópteros, himenóptero=himenópteros, díptero=dípteros, ortóptero=ortópteros, hemíptero=hemípteros, odonato=odonatos, blatodeo=blátido, mántido=mántidos, isóptero=isópteros, neuróptero=neurópteros, tricóptero=tricópteros, efemeróptero=efemerópteros, dermáptero=dermápteros, sifonáptero=sifonápteros, ftiráptero=ftirápteros, tisanóptero=tisanópteros, mecóptero=mecópteros, megalóptero=megalópteros, rafidióptero, embióptero, zoráptero, estrepsíptero, mantofasmatodeo, grilloblatodeo, zigentomo, arqueognato, homóptero=homópteros, heteróptero=heterópteros, curculiónido=curculiónidos, crisomélido, cerambícido, escarabeido, lucánido, coccinélido, cicindela, ninfálido, papiliónido, pierido, licénido, esfíngido, noctuido, geométrido, satúrnido, bombícido, véspido, ápido, formícido, icneumónido, bracónido, calcídido, culícido, múscido, tábanido, califórido, tefrítido, cecidómido, quironómido, simúlido, psicódido=mosca del desagüe, cicádido, áfido, aleuródido, cóccido, pentatómido, redúvido, gérrido, nepa=escorpión de agua, belostomátido=chinche gigante de agua, acrídido, tetigónido, grílido, gríllotálpido, libelúlido, ésnido, caballito del diablo azul, agrión",
 5: "hormiga de terciopelo, avispa esmeralda, avispa tarántula=halcón de las tarántulas, avispa de la madera, avispa alfarera, abeja cortadora de hojas, abeja sin aguijón, abejorro carpintero, mosca ladrona=asílido, mosca abeja=bombílido, mosca soldado, mosca de la piedra, mosca de mayo, mosca botfly=tórsalo, moscardón del caballo=gasterophilus, rezno, hipoboscido=mosca piojo, piojo del pubis, piojo de las aves, piojillo, ácaro?, escarabajo de la biblioteca, piojo de los libros=psocóptero, escarabajo de las alfombras=antreno, derméstido, escarabajo del tabaco, carcoma grande, polilla de los alimentos, escarabajo del pan, gorgojo del trigo, gorgojo de la judía, taladro del maíz, polilla del tomate=tuta absoluta, mosca minadora, gusano cogollero, langosta migratoria, saltamontes de antenas largas, saga pedo, grillo de las cavernas, weta, mantis diablo, mantis hoja muerta, empusa, insecto palo gigante, phasmido espinoso, cigarra de Taiwán, chinche hedionda, chinche del pino, escarabajo rinoceronte europeo, escarabajo estercolero, escarabajo minotauro, escarabajo pelotero sagrado, cárabo dorado, escarabajo violín, escarabajo jirafa, escarabajo diablo, gorgojo jirafa, oruga de la mariposa, polilla esfinge, polilla tigre, polilla zigena, mariposa cleopatra, limonera, vanesa=vanesa de los cardos, almirante rojo, numerada, tornasolada, maculinea, mariposa ala de pájaro, mariposa cristal, mariposa calavera"
},
"especia": {
 1: "pimienta, pimentón, orégano, comino, canela, azafrán, perejil, albahaca, romero, tomillo, laurel=hoja de laurel, curry, ajo, nuez moscada, clavo, jengibre, cúrcuma",
 2: "menta, hierbabuena, cilantro, eneldo, estragón, salvia, cebollino, guindilla=chile, cayena=pimienta de cayena, pimienta negra, pimienta blanca, pimienta rosa, pimienta de Jamaica=pimienta inglesa, vainilla, anís=anís verde=matalahúva, anís estrellado=badiana, hinojo, cardamomo, mostaza=semillas de mostaza, sésamo=ajonjolí, alcaravea, ajo en polvo, cebolla en polvo, pimentón de la Vera, pimentón dulce, pimentón picante, paprika, ras el hanout, garam masala, zaatar=za'atar, hierbas provenzales, finas hierbas, mejorana, ajedrea, perifollo, apio, lavanda, manzanilla, regaliz, chile en polvo, chipotle, ñora, wasabi, ajo negro, sumac=zumaque, fenogreco=alholva, cinco especias chinas, poleo, melisa=toronjil, hierba luisa=cedrón=verbena de Indias, citronela=hierba limón=lemongrass, hoja de lima kaffir=lima kaffir, clavo de olor, enebro=bayas de enebro, pimienta verde, pimienta de Sichuan, galanga, tamarindo, achiote=annatto, harissa, adobo, sazonador, sal de ajo, ajo granulado, perejil seco, orégano seco, guindilla de cayena, pimiento choricero, chile ancho, comino molido, canela en rama, canela molida, vainas de vainilla, semillas de amapola=amapola, semillas de hinojo, cilantro en grano, mezcla de especias, especias morunas, pimienta en grano, pimienta molida, cebollino picado",
 3: "pimienta larga, pimienta cubeba, pimienta de Tasmania, amchur=mango en polvo, asafétida, ajowan, mahlab, macis, semillas de apio, pimiento de Espelette=piment d'Espelette, guindilla de Ibarra, chile guajillo, chile pasilla, chile habanero=habanero, jalapeño, ají amarillo, ají panca, ají=ají molido, epazote, hoja santa, berbere, baharat, dukkah, togarashi=shichimi, sansho, bouquet garni, perejil rizado, tomillo limonero, orégano mexicano, levístico=apio de monte, borraja, ruda, hisopo, artemisa, angélica, acedera, shiso=perilla, albahaca tailandesa, albahaca morada, menta piperita, poleo menta, cardamomo negro, cassia=canela de China, haba tonka, mostaza negra, kalonji=comino negro=nigella, sésamo negro, rábano picante=raifort, jengibre en polvo, cúrcuma en polvo, curry de Madrás, curry rojo, curry verde, colombo, tandoori masala, chaat masala, panch phoron, quatre épices, jerk, cajún=especias cajún, sazón, cinco pimientas, ajenjo, marrubio, tomillo salsero, cantueso, mastranzo, hierba de San Juan, ajedrea de jardín, mejorana silvestre, culantro, pandan, hojas de curry, sal de apio, pimentón ahumado, guindilla roja, piri piri, peperoncino, chile de árbol, chile ojo de pájaro, sriracha, gochugaru, ajo de oso, ajo silvestre, cebolleta, hierbas de la Provenza, herbes de Provence, sal de hierbas, especias para pinchos, especias para paella, azafrán en hebra, azafrán de la Mancha, cúrcuma fresca, jengibre fresco, galanga fresca",
 4: "pimienta de Guinea=granos del paraíso=malagueta, pimienta de Sichuan verde, pimienta de Timut=timut, pimienta voatsiperifery, pimienta de Kampot, pimienta de Tellicherry, alcaravea negra, comino de prado, carvi, hinojo de mar, salicornia, silfio, galanga menor, cúrcuma blanca, zedoaria, jengibre de Java, kencur, asafétida en polvo, ajwain, anardana=semillas de granada, kokum, kasuri methi, curry leaves, nuez moscada en polvo, macis molido, cardamomo verde, cardamomo de Nepal, vainilla de Tahití, vainilla de Madagascar, vainilla bourbon, regaliz de palo, raíz de regaliz, palo dulce, zarzaparrilla, sasafrás, filé, raíz de lirio, azahar, agua de azahar, pétalos de rosa, rosa damascena, lavanda culinaria, flor de saúco, flor de hibisco, camomila, hierba gatera, melilotus, aspérula, ajedrea de montaña, tomillo de limón, tomillo serpol=serpol, orégano de Creta, orégano griego, mejorana de Cerdeña, salvia de Dalmacia, romero silvestre, laurel de Indias, hoja de pandan, hoja de banano, hierba de canónigo, perifollo oloroso, mirra, incienso, mastique=almáciga, mahleb, sumaq, za'atar sirio, dukka, advieh, hawaij, khmeli suneli, adjika, zhug, mitmita, shichimi togarashi, furikake, gomasio",
 5: "cinnamon, pepper, saffron, cumin, basil, thyme, rosemary, parsley, nutmeg, ginger, turmeric, coriander, paprika ahumada, pimentón de Murcia, azafrán de Irán, azafrán de Cachemira, pimienta de Brasil, pimienta del Perú, falso pimentero, molle, pimienta rosa brasileña, sal negra=kala namak, sal ahumada, especias árabes, especias indias, especias mexicanas, ajo morado de Las Pedroñeras, cebolla deshidratada, apio de monte seco, angélica confitada, genciana, cálamo aromático, cubeba, raíz de jengibre, rizoma de cúrcuma, betel, hoja de betel, kaffir, combava, yuzu, sansho verde, sésamo dorado, semillas de cilantro, semillas de comino, semillas de alcaravea, semillas de eneldo, semillas de fenogreco, semillas de nigella, semillas de anís"
},
"ciudad_francia": {
 1: "París=Paris, Marsella=Marseille, Lyon=Lion=Lyón, Toulouse=Tolosa, Niza=Nice, Burdeos=Bordeaux, Nantes, Estrasburgo=Strasbourg, Lille=Lila, Montpellier, Cannes, Biarritz, Lourdes, Perpiñán=Perpignan, Bayona=Bayonne, Rennes, Grenoble, Carcasona=Carcassonne",
 2: "Aviñón=Avignon, Arlés=Arles, Nimes=Nîmes, Reims, Ruan=Rouen, El Havre=Le Havre, Calais, Dunkerque, Amiens, Orleans=Orléans, Tours, Angers, Le Mans=Mans, Dijon, Besanzón=Besançon, Metz, Nancy, Mulhouse, Colmar, Clermont-Ferrand, Limoges, Poitiers, La Rochelle, Brest, Saint-Malo, Caen, Cherburgo=Cherbourg, Pau, Hendaya=Hendaye, San Juan de Luz=Saint-Jean-de-Luz, Saint-Étienne, Tolón=Toulon, Antibes, Saint-Tropez, Aix-en-Provence, Ajaccio, Bastia, Versalles=Versailles, Chamonix, Annecy, Chambéry, Lorient, Quimper, Vannes, Troyes, Chartres, Fontainebleau, Saint-Denis, Calvi, Cognac, Narbona=Narbonne, Béziers, Sète, Grasse, Mentón=Menton, Évian=Evian, Vichy, Chantilly, Saint-Nazaire, Valence, Bourges, Auxerre, Beauvais, Lens, Arras, Boulogne-sur-Mer, Deauville, Honfleur, Bayeux, Angulema=Angoulême, Bergerac, Albi, Montauban, Tarbes, Dax, Arcachon, Saint-Émilion, Blois, Amboise, Orange, Cassis, Fréjus, Verdún=Verdun, Sedán=Sedan, Épernay, Mont-Saint-Michel=Monte Saint-Michel, Bonifacio, Saint-Jean-Pied-de-Port=San Juan de Pie de Puerto, Colliure=Collioure",
 3: "Mâcon, Nevers, Compiègne, Soissons, Laon, Saint-Quentin, Valenciennes, Douai, Roubaix, Tourcoing, Le Touquet, Étretat, Lisieux, Évreux, Alençon=Alenzón, Laval, Saint-Brieuc, Morlaix, Dinan, Dinard, Carnac, Cholet, Niort, Périgueux, Sarlat=Sarlat-la-Canéda, Cahors, Rodez, Agen, Auch, Foix, Céret, Prades, Font-Romeu, Mont-de-Marsan, Libourne, Royan, Rochefort, Saintes, Châtellerault, Chinon, Saumur, Vierzon, Châteauroux, Montluçon, Moulins, Le Puy-en-Velay, Aurillac, Brive=Brive-la-Gaillarde, Tulle, Guéret, Millau, Montélimar, Carpentras, Cavaillon, Salon-de-Provence, Martigues, Aubagne, La Ciotat, Hyères, Saint-Raphaël, Draguignan, Digne=Digne-les-Bains, Gap, Briançon, Sisteron, Aix-les-Bains, Thonon=Thonon-les-Bains, Annemasse, Albertville, Bourg-en-Bresse, Villeurbanne, Vienne, Roanne, Chalon-sur-Saône, Beaune, Sens, Belfort, Montbéliard, Épinal, Charleville-Mézières, Thionville, Haguenau, Sélestat, Saverne, Lunéville, Bar-le-Duc, Chaumont, Langres, Châlons-en-Champagne, Meaux, Melun, Provins, Saint-Germain-en-Laye, Boulogne-Billancourt, Neuilly-sur-Seine=Neuilly, Nanterre, Créteil, Argenteuil, Montreuil, Vincennes, Évry, Cergy, Pontoise, Giverny, Corte, Porto-Vecchio, Rocamadour, Vézelay, Conques, Èze, Saint-Paul-de-Vence, Vence, Gordes, Roussillon, Moustiers-Sainte-Marie, Oloron-Sainte-Marie, Orthez, Saint-Gaudens, Bagnères-de-Luchon=Luchon, Lannemezan, Argelès-Gazost, Cauterets, Saint-Lary-Soulan, Castres, Carmaux, Figeac, Villefranche-de-Rouergue",
 4: "Cayena, Fort-de-France, Pointe-à-Pitre, Basse-Terre, Saint-Denis de la Reunión, Saint-Pierre, Nouméa, Papeete, Mamoudzou, Kourou, Saint-Laurent-du-Maroni, Le Lamentin, Les Abymes, Saint-Paul, Le Tampon, Saint-Louis, Hazebrouck, Armentières, Béthune, Cambrai, Maubeuge, Abbeville, Saint-Omer, Étaples, Berck, Fécamp, Dieppe, Eu, Le Tréport, Granville, Avranches, Coutances, Saint-Lô, Vire, Falaise, Argentan, Flers, Mayenne, Fougères, Vitré, Lannion, Paimpol, Guingamp, Concarneau, Douarnenez, Quimperlé, Pont-Aven, Auray, Pontivy, Redon, Ancenis, La Baule, Pornic, Les Sables-d'Olonne, La Roche-sur-Yon, Fontenay-le-Comte, Parthenay, Bressuire, Thouars, Loudun, Montmorillon, Confolens, Jarnac, Barbezieux, Marmande, Villeneuve-sur-Lot, Nérac, Condom, Lectoure, Mirande, Lavelanet, Pamiers, Limoux, Castelnaudary, Quillan, Lodève, Lunel, Agde, Pézenas, Alès, Uzès, Beaucaire, Tarascon, Saint-Rémy-de-Provence, Les Baux-de-Provence, Apt, Manosque, Forcalquier, Pertuis, Vaison-la-Romaine, Bollène, Nyons, Die, Crest, Romans-sur-Isère, Annonay, Privas, Aubenas, Mende, Florac, Le Puy, Brioude, Issoire, Thiers, Riom, Volvic",
 5: "Mata-Utu, Marigot, Gustavia, Dzaoudzi, Le Port, Saint-Benoît, Saint-André, Sainte-Marie, Rémire-Montjoly, Matoury, Le Gosier, Baie-Mahault, Sainte-Anne, Schœlcher=Schoelcher, Le Robert, Faa'a, Punaauia, Pirae, Uturoa, Dumbéa, Mont-Dore, Païta, Bourg-Saint-Maurice, Val-d'Isère, Tignes, Courchevel, Méribel, Megève, Morzine, Avoriaz, Les Deux Alpes, L'Alpe d'Huez=Alpe d'Huez, Serre Chevalier, Isola, Auron, Barcelonnette, Embrun, Modane, Saint-Jean-de-Maurienne, Moûtiers, Sallanches, Cluses, Bonneville, Saint-Gervais-les-Bains, Évian-les-Bains, Divonne-les-Bains, Gex, Ferney-Voltaire, Oyonnax, Nantua, Belley, Pérouges, Trévoux, Villefranche-sur-Saône, Tarare, Givors, Vénissieux, Vaulx-en-Velin, Bron, Rillieux-la-Pape, Caluire-et-Cuire, Écully, Oullins, Saint-Priest, Meyzieu, Décines-Charpieu, Montreuil-sur-Mer, Guînes, Ardres, Gravelines, Bergues, Cassel, Bailleul, Lomme, Villeneuve-d'Ascq, Wattrelos, Croix, Marcq-en-Barœul, Lambersart, Seclin, Liévin, Hénin-Beaumont, Carvin, Bruay-la-Buissière, Saint-Amand-les-Eaux, Condé-sur-l'Escaut, Denain, Le Cateau-Cambrésis, Avesnes-sur-Helpe, Hirson, Guise, Vervins, Chauny, Noyon, Senlis, Crépy-en-Valois, Clermont, Creil, Méru"
},
})
MANO["raza_gato"] = {
 1: "siamés=siames=gato siamés, persa=gato persa, esfinge=sphynx=gato esfinge=gato sin pelo, maine coon, europeo común=europeo=gato europeo=común europeo=común=gato común=european shorthair, angora=angora turco=gato angora, bengalí=bengala=bengal, british shorthair=británico de pelo corto=británico, ragdoll, azul ruso=ruso azul, scottish fold=fold escocés",
 2: "bosque de Noruega=noruego=gato de bosque de Noruega=noruego del bosque=bosque noruego, siberiano=gato siberiano, sagrado de Birmania=birmano=birman, burmés=burmese, abisinio, exótico=exótico de pelo corto=exotic shorthair, himalayo, devon rex, cornish rex, savannah=sabana, oriental=oriental de pelo corto, van turco=turco van=turkish van, bombay, munchkin, manx=gato de la isla de Man, bobtail japonés=japanese bobtail, american shorthair=americano de pelo corto, chartreux=cartujo, somalí, tonkinés, ocicat, balinés, habana=havana brown, korat, singapura, selkirk rex, laperm, peterbald, donskoy=don sphynx, ragamuffin, toyger, bambino, american curl=curl americano, snowshoe, nebelung, burmilla, highlander, chausie, british longhair=británico de pelo largo, scottish straight, levkoy ucraniano=levkoy, mau egipcio=egipcio, persa chinchilla=chinchilla",
 3: "cymric, kurilian bobtail=bobtail de las Kuriles, american bobtail=bobtail americano, pixie-bob, mekong bobtail, thai=siamés tradicional, khao manee, sokoke, gato de Chipre=cyprus, aegean=gato del Egeo, arabian mau, australian mist, asian, lykoi=gato lobo, javanés, angora turco",
 4: "minskin, dwelf, elf=elfo, serengeti, kanaani, toybob, minuet=napoleón, skookum, oregon rex, york chocolate, chantilly-tiffany=chantilly, seychellois, foldex, raas, tiffanie, german rex, ural rex, lambkin",
 5: "pelo corto brasileño=brazilian shorthair, california spangled, ceylon, safari, cheetoh, sam sawet, suphalak, colorpoint shorthair, highland fold, american wirehair, bengalí de pelo largo=cashmere, ragdoll mitted, siberiano neva masquerade=neva masquerade, savannah f1, exótico de pelo largo, oriental de pelo largo"
}
MANO.update({
"pescado": {
 1: "merluza=merluzas, bacalao, atún=atun, salmón=salmon, sardina=sardinas, boquerón=boquerones, anchoa=anchoas, dorada=doradas, lubina=lubinas, lenguado, rape, trucha=truchas, caballa=caballas, rodaballo, pez espada=emperador, bonito, besugo, mero, gallo",
 2: "pescadilla, jurel=chicharro=chicharros, salmonete=salmonetes, bacaladilla=lirio, rosada, panga, tilapia, perca, carpa, anguila=anguilas, angula=angulas, gula=gulas, cazón=bienmesabe, raya, congrio, arenque=arenques, chanquete=chanquetes, palometa, japuta, cabracho, sargo, pargo, corvina, abadejo, fletán=halibut, platija, acedía=acedías, bonito del norte, atún rojo, albacora, melva, verdel, xarda, rubio, rascacio, gallineta, mújol=lisa, róbalo, cherna, marrajo, tintorera, tiburón, pez limón=seriola, lucio, esturión, sardinilla, espadín, boga, breca, dentón, aguja, faneca, merlán, carbonero, maruca, solla, san pedro=pez de san pedro, skrei=bacalao skrei, pez globo=fugu, emperador a la plancha, lamprea, mojarra, salpa, bacoreta, listado, reo, trucha arcoíris=trucha arcoiris, salmón ahumado, pez mantequilla, perca del Nilo, sábalo, alosa",
 3: "lucioperca, black bass=perca americana=bass, barbo, tenca, gobio, bagre, siluro, pez gato, carpín, cacho, piscardo, bermejuela, colmilleja, salvelino=trucha de arroyo, tímalo, coregono, pez blanco, oblada, herrera, mabra, baila, lubina salvaje, dorada salvaje, chopa, raspallón, vidriada, sargo picudo, sargo breado, borriquete, corvallo=corvina negra, verrugato, roncador, gallo de San Pedro, gallo pedro, peón, golondrina=bejel, arete, cuco, rubio armado, araña=pez araña=escorpión, cabracho rojo, gallineta nórdica, rascacio negro, escórpora, sapo=pejesapo, rape negro, rape blanco, maruca azul, brótola, locha, mollera, bertorella, granadero, sable=pez sable, pez cinto, espadilla, aguja palá, marlín=marlin, pez vela, pez luna, abadejo de Alaska, carbonero de Alaska=pollock, tambor, rémol, cabrilla, serrano, vaquita, mero bonito, falso abadejo, gitano, anjova=anchova=pez azul, palometa negra, pez de roca, lorito, pez loro, vieja colorada=vieja, sama, bocinegro, burro, cherne, alfonsiño=alfonsino, catalufa, besugo de la pinta, aligote, goraz, pancho, garapello, morena, morena negra, congrio negro, safio, espadín del Báltico, papalina, alacha, sardinela, boga de mar",
 4: "sollo, beluga=esturión beluga, sterlet, esturión siberiano, anguila europea, anguila japonesa=unagi, angula del Nalón, lamprea marina, lamprea de río, salmón atlántico, salmón del Pacífico, salmón rosado, salmón plateado=coho, salmón rojo=sockeye, salmón real=chinook, salmón keta=keta, trucha marina, trucha común, trucha alpina, chopa negra, sargo real, dorada de estero, lubina de estero, mújol de cabeza plana, galupe, capitán, lisa dorada, lisa negra, alburno, pardilla, madrilla, loina, cacho ibérico, boga del Duero, boga del Tajo, barbo comizo, barbo de Graells, carpa espejo, carpa koi, carpa plateada, carpa herbívora, carpín dorado, siluro europeo, pez gato americano, pez gato del canal, tilapia del Nilo, tilapia roja, panga vietnamita, basa, perca dorada, perca trepadora, pez cabeza de serpiente, arapaima=paiche, tambaquí, pacú, cachama, surubí, dorado de río, piraña, escolar, ruvetto, opah=pez luna real, pez espada del Pacífico, atún blanco, atún claro=rabil, atún patudo=patudo, atún listado, atún de aleta amarilla, bonito del Pacífico, carite, sierra, peto, wahoo, mahi mahi=dorado=lampuga, lampuga, pámpano, palometón, serviola, pez limón del Japón=hamachi, jurel dentón, cobia, pez rey, marlín azul, marlín blanco, tiburón azul=tintorera, cailón, marrajo dientuso, mielga, pintarroja=lija, alitán, musola, galludo, quelvacho, raya de clavos, raya pintada, raya mosaica, chucho, pez guitarra, obispo, pez martillo",
 5: "lenguado senegalés, lenguado de arena, lenguado de roca, tapaculo, solleta, platija europea, solla americana, mendo=falso lenguado, gallo del norte, gallo de cuatro manchas, rodaballo salvaje, rémol de piedra, halibut negro=fletán negro, limanda, sardina del Pacífico, sardina japonesa, anchoveta, boquerón del Cantábrico, bocarte, parrocha, xouba, jurel del Pacífico, chicharro de Canarias, tasarte, palometa de Canarias, sama de pluma, sama roquera, pargo colorado, pargo rojo, pargo criollo, huachinango, corvina peruana, merluza austral, merluza del Cabo, merluza de Chile, merluza argentina, merluza de pincho, merluza negra=bacalao de profundidad, maragota, budión, tordo, doncella, julia, raspallón del Mediterráneo, castañola, salmonete de roca, salmonete de fango, trilla, burrito, pez ballesta, pez cofre, pez erizo, pez escorpión, pez piedra, pez sapo, sable negro=espada negro, pez de San Martín, pez reloj anaranjado=reloj, gallineta del norte, cabra, bertorella común, faneca noruega, eglefino=haddock, bacalao del Pacífico, bacalao de Groenlandia, abadejo atlántico, carbonero común, eperlano, capelán, lucio europeo, lucio americano, pejerrey, sabalote, chanos, sapito, piscardo común, tenca dorada, colín, colín de Alaska, hoki, granadero azul, rosada del Cabo, ling, barramundi, tilapia azul, kingklip"
},
"redondo": {
 1: "pelota=pelotas=balón=balon, rueda=ruedas, moneda=monedas, plato=platos, reloj, luna=la luna, sol=el sol, pizza, naranja, círculo=circulo, bola=bolas, globo, anillo, botón=botones, cd=disco, galleta, donut=dónut=donuts, tierra=la tierra=planeta, ojo=ojos",
 2: "canica=canicas, perla=perlas, guisante=guisantes, uva=uvas, cereza=cerezas, tomate, sandía, melón, aceituna, mandarina, pomelo, manzana, melocotón, ciruela, coco, arándano, garbanzo, lenteja, hamburguesa, tarta, queso, mesa redonda, tapa, tapón, chapa, lata, taza, vaso, cuenco=bol, sartén, olla, cazuela, volante, rotonda, plaza de toros, noria, aro=aros, hula hoop=hula hula, diana, frisbee=disco volador, yoyó=yoyo, peonza, bombilla, lupa, lente, gafas redondas, espejo redondo, ojo de buey, tapa de alcantarilla=alcantarilla, pandereta, tambor, platillo, vinilo=disco de vinilo, dvd, blu-ray, pomo, ombligo, pezón, emoji, pupila, iris, neumático, engranaje, arandela, medalla, crepe, tortita, galleta maría, oreo=galleta oreo, rosquilla, rosco, roscón=roscón de reyes, bagel, ferrero rocher, bombón, trufa, albóndiga, buñuelo, profiterol, bola de helado, bola de nieve, bola de discoteca, bola de billar, bola de bolos, bola de navidad, bola del mundo=globo terráqueo, burbuja=pompa=pompa de jabón, flotador, salvavidas, cascabel, letra o=o, cero, punto, pulsera, pendiente de aro, ruleta, brújula, salami, chorizo en rodajas=rodaja, rodaja de limón, cebolla, rábano, calabaza, lichi, grosella, mora, frambuesa, mandala, sello, pastilla=pastillas, botón del ascensor, puck=disco de hockey, plato de ducha redondo, iglú, tienda de campaña iglú, pozo, cabeza, calva, barriga, culo, teta=pecho, rueda de bici, rueda de coche",
 3: "moneda de euro=euro, céntimo, paraguas abierto, sombrilla, sombrero, boina, txapela, gorro, casco, cúpula, iglesia de planta circular, panteón, coliseo, estadio, plaza circular, fuente, rosetón, vidriera, columna, tubería, tubo, cañería, túnel, bote, frasco, tarro, jarrón, pecera, maceta, cubo, barril, tonel, barrica, bidón, depósito, silo, faro, torre redonda, castillo de arena, cráter, atolón, lago redondo, charco, gota, gota de agua, lágrima, granizo, piedra de río, canto rodado, guijarro, huevo de codorniz, huevo frito, yema, gofre redondo, tortilla, tortilla de patatas, quiche, empanada redonda, coca, pan de payés, hogaza, bollo, panecillo, mollete, pan bao, pan de hamburguesa, macaron, polvorón, mantecado, alfajor, cookie, magdalena, cupcake, muffin, bizcocho, flan, gelatina, pudin, mochi, takoyaki, falafel, arancini, ensaimada, caracola, palmera, sushi=maki, rollito, piruleta, chupa chups=chupachups, chicle de bola, caramelo, gominola, pipa de calabaza, avellana, nuez, castaña, bellota, cacahuete, garbanzo tostado, pimienta en grano, grano de café, ojo de pez, burbuja de aire, planeta júpiter, marte, saturno, estrella, átomo, célula, óvulo, virus, bacteria, antena parabólica=parabólica, satélite, radar, altavoz, auriculares, cascos, micrófono, webcam, objetivo de cámara, lente de contacto=lentilla, monóculo, telescopio, prismáticos, cerradura, mirilla, enchufe, interruptor, bombo, bongo, timbal, gong, tambor de lavadora, lavadora=puerta de la lavadora, ventilador, hélice, molino, torno, rueda de la fortuna, tiovivo, carrusel",
 4: "mesa camilla, taburete, puf, alfombra redonda, cama redonda, espejo de baño, tocador, lámpara de techo, plafón, foco, flexo, ventana de ojo de buey, claraboya, sumidero, desagüe, rejilla, tapacubos, llanta, buje, rodamiento, cojinete, polea, piñón, plato de bici, corona, tuerca redonda, junta tórica, anillo de boda=alianza, sortija, aro de baloncesto=canasta, aro de gimnasia, rueda de hámster, pelota de tenis, pelota de golf, pelota de pimpón=pelota de ping pong, balón de fútbol, balón de baloncesto, balón de playa, pelota antiestrés, pelota de goma, bola de petanca=petanca, bola de croquet, bolo, ficha de parchís, ficha de damas, ficha de casino=ficha de póker, ficha, botón del mando, tecla redonda, ruedecita del ratón, trackball, termostato, temporizador, dial, rueda de la radio, manecilla, esfera del reloj, despertador, reloj de pared, cronómetro, brújula de bolsillo, medallón, camafeo, colgante, broche, chapa de propaganda, pin, pegatina redonda, gomet, posavasos, salvamanteles, plato de postre, platillo de taza, bandeja redonda, molde de tarta, pizzera, sartén de crepes, paellera, wok, tapa de olla, tapadera, tapón de corcho, corcho, chapa de botella, anilla de lata, lata de atún, quesito, camembert, brie, queso de bola, bola de mozzarella=mozzarella, burrata, tortellini, ravioli redondo, ñoqui, pelota de fútbol sala",
 5: "esfera, circunferencia, disco solar, eclipse, halo, aureola, corona solar, luna llena, anillo de Saturno, órbita, ojo del huracán, remolino, tornillo sin fin, rueda de molino, piedra de molino, rueda hidráulica, noria de agua, carrete, bobina, rollo de papel higiénico=rollo, rollo de cinta adhesiva=celo, cinta métrica, ovillo, ovillo de lana, madeja, bola de lana, bola de pelo, pompón, borla, kumquat, naranja china, grosella espinosa, uva pasa=pasa, alcaparra, bayas de goji, perla de tapioca, bolitas de tapioca, caviar, huevas, huevas de salmón, perlas de cuscús, cuscús israelí, bolita de anís, gragea, lacasitos, conguitos, m&m's=m&m, maltesers, bolitas de chocolate, cereales de bolitas=choco krispies=chocapic=smacks, cheerios, aros de cebolla, aros de calamar, rosquilletas, rosquillas de anís, bombas, bomba de la Barceloneta, buñuelo de viento, hostia=hostia consagrada=oblea, oblea, rosco de vino, roscos de Reyes, tortel, rosca, bagel de sésamo, donette=donettes, tronco de árbol cortado=tronco, anillo de árbol, rodaja de tronco, bobina de cable, tambor de cable, carrete de pesca, sedal, rueda de carro, rueda de tractor, rueda de repuesto, neumático de bici, cámara de aire, balsa redonda, flotador de donut, colchoneta redonda"
},
"cancion_rosalia": {
 1: "Malamente, Despechá=Despecha, Con altura, Saoko, Bizcochito, La fama, Berghain, Motomami, Candy, Hentai, Pienso en tu mirá=Pienso en tu mirada, Que no salga la luna, Aute Cuture=Aute Couture, Linda, Chicken Teriyaki, Di mi nombre, Yo x ti tú x mí=Yo por ti tú por mí, Dolerme, Tuya, Beso",
 2: "Bagdad, De aquí no sales, Juro que, A palé=A pale, TKN, Lo vas a olvidar, Milionària=Millonaria, La combi Versace, Delirio de grandeza, Diablo, Bulerías, Como un G, Sakura, Cuuuuuuuuuute=Cute=Cuuute=Cuuuute=Cuuuuute=Cuuuuuute=Cuuuuuuute=Cuuuuuuuute=Cuuuuuuuuute=CUUUUuuuuuute, Vampiros, LLYLM, La Perla, Reliquia, Porcelana, Mio Cristo piange diamanti, Sauvignon Blanc, Dios es un stalker, Catalina, Antes de morirme, Relación remix=Relación, La noche de anoche, Me quedo contigo",
 3: "Reniego, Preso, Nana, Maldición, A ningún hombre, Fucking Money Man, G3 N15, Abcdefg, Thank yu=Thank you, Promesa, Divinize, Sexo violencia y llantas, La yugular, De madrugá=De madrugada, Magnolias, Memória=Memoria, Novia robot, Mundo nuevo, Brillo, Blinding Lights remix=Blinding Lights",
 4: "Focu ranni, Jeanne, La rumba del perdón, De plata, Aunque es de noche, Nos quedamos solos, Barefoot in the park",
 5: "Por mi puerta no lo busques, Te venero, Si tú supieras compañero, La hija de Juan Simón"
},
"star_wars": {
 1: "Darth Vader=Vader=Lord Vader, Luke Skywalker=Luke, Han Solo=Han, Leia=Princesa Leia=Leia Organa, Chewbacca=Chewie=Chewbaca, Yoda=Maestro Yoda, R2-D2=R2D2=Arturito=Erre Dos, C-3PO=C3PO=Citripio, Obi-Wan Kenobi=Obi-Wan=Obi Wan=Ben Kenobi=Kenobi, Anakin Skywalker=Anakin, Palpatine=Emperador=Darth Sidious=Sidious=Emperador Palpatine, Darth Maul=Maul, Grogu=Baby Yoda, Mandaloriano=Mando=Din Djarin, Kylo Ren=Ben Solo, Rey=Rey Skywalker, Boba Fett, Jabba=Jabba el Hutt, Padmé=Padmé Amidala=Amidala=Reina Amidala, Stormtrooper=soldado imperial=soldado de asalto",
 2: "Jar Jar Binks=Jar Jar, Qui-Gon Jinn=Qui Gon, Mace Windu, Conde Dooku=Dooku=Darth Tyranus, General Grievous=Grievous, Lando Calrissian=Lando, Ewok=ewoks, Wookiee, Jawa=jawas, Wicket, Snoke=Líder Supremo Snoke, Finn, Poe Dameron=Poe, BB-8=BB8, Capitana Phasma=Phasma, Ahsoka Tano=Ahsoka, Rose Tico, Maz Kanata, Jyn Erso, Cassian Andor=Andor, K-2SO, Tarkin=Grand Moff Tarkin, Almirante Ackbar=Ackbar, Mon Mothma, Jango Fett, Greedo, Watto, Sebulba, Shmi Skywalker, Tío Owen=Owen Lars, Tía Beru=Beru, Bail Organa, Capitán Rex, Comandante Cody, Cad Bane, Asajj Ventress=Ventress, Ezra Bridger=Ezra, Kanan Jarrus=Kanan, Hera Syndulla=Hera, Sabine Wren=Sabine, Zeb, Chopper, Thrawn=Gran Almirante Thrawn, Bo-Katan, Moff Gideon, Greef Karga, Cara Dune, IG-11, Fennec Shand, Hux=General Hux=Armitage Hux, Qi'ra, Tobias Beckett=Beckett, L3-37, Wedge Antilles=Wedge, Rancor, Sarlacc, porg=porgs, Tauntaun, Wampa, droide de combate=droides, clon=soldado clon=clones, Darth Plagueis, Gran Inquisidor, Cal Kestis, Saw Gerrera, Krennic=Orson Krennic, Galen Erso, Chirrut Îmwe=Chirrut, Baze Malbus, Bodhi Rook, Dryden Vos, Enfys Nest, Babu Frik, Zorii Bliss, Jannah, Holdo=Almirante Holdo, Kuiil, la Armera, Luthen Rael=Luthen, Syril Karn, Dedra Meero",
 3: "Ki-Adi-Mundi, Plo Koon, Kit Fisto, Aayla Secura, Shaak Ti, Luminara Unduli, Barriss Offee, Yaddle, Depa Billaba, Saesee Tiin, Agen Kolar, Eeth Koth, Even Piell, Oppo Rancisis, Adi Gallia, Stass Allie, Nute Gunray, Rune Haako, Wat Tambor, San Hill, Poggle el Menor, Shu Mai, Passel Argente, Sabé, Capitán Panaka=Panaka, Capitán Typho, Jefe Nass=Boss Nass, Sio Bibble, Fives, Echo, Hunter, Wrecker, Tech, Crosshair, Omega, Lote Malo=Bad Batch, Savage Opress, Madre Talzin, Hondo Ohnaka=Hondo, Embo, Aurra Sing, Satine Kryze=Satine, Pre Vizsla, Almec, Gar Saxon, Agente Kallus=Kallus, Séptima Hermana, Quinto Hermano, Octavo Hermano, Segunda Hermana=Trilla, Reva=Tercera Hermana, Cere Junda, Greez Dritus=Greez, BD-1, Merrin, Darth Revan=Revan, Darth Malak, Darth Bane, Starkiller=Galen Marek, Mara Jade, Jacen Solo, Jaina Solo, Kyle Katarn, Paz Vizsla, Cobb Vanth, Peli Motto, Mayfeld=Migs Mayfeld, Doctor Pershing, Bix Caleen, Maarva Andor, Kino Loy, Vel Sartha, Cinta Kaz, Baylan Skoll, Shin Hati, Morgan Elsbeth, Marrok, Huyang, Sol=Maestro Sol, Mae, Osha, Qimir=el Extraño, Vernestra Rwoh, Jecki Lon, Yord Fandar, Bazil, Torbin, Kelleran Beq, Jod Na Nawood=Jod, Wim, Neel, Fern, KB, SM-33, Val, Rio Durant, Kaydel Ko Connix=Connix, Pryde=General Pryde, D-O, Lor San Tekka, Unkar Plutt, Teedo, DJ, Biggs Darklighter=Biggs, Bossk, IG-88, Dengar, 4-LOM, Zuckuss, Max Rebo, Sy Snootles, Salacious Crumb, Bib Fortuna, Oola, R5-D4, droideka, Gonk=droide gonk, 2-1B, EV-9D9, Zam Wesell, Lama Su, Taun We, Dexter Jettster, Nien Nunb, Lobot, Jerjerrod=Moff Jerjerrod, Piett=Almirante Piett, Ozzel, Veers=General Veers, Dak Ralter, Porkins, Mon Calamari, bantha=banthas, dewback, mynock, gungan=gungans, Hutt, Tusken=moradores de las arenas=incursores tusken, Sith, Jedi, caballero de Ren=caballeros de Ren, soldado de la muerte=death trooper, scout trooper=soldado explorador, snowtrooper, guardia real imperial, Inquisidor",
 4: "Cliegg Lars, Breha Organa, Ben Skywalker, Elia Kane, Kanjiklub, Guavian, Lady Proxima, Moloch, Bistan, Pao, Edrio Two Tubes, Weeteef Cyubee, Two Tubes, Ruescott Melshi=Melshi, Draven=General Draven, Tivik, Lyra Erso, Ponda Baba, Doctor Evazan, Momaw Nadon=Cabeza de martillo, Figrin D'an, Garindan, Wuher, Kabe, Muftak, Labria, Walrus Man, Snaggletooth, Pote Snitkin, Yarna, Ree-Yees, Malakili, Gamorreano=guardia gamorreano, Ephant Mon, Rystáll, Lyn Me, Joh Yowza, Droopy McCool, Barada, Klaatu, Nikto, Quarren, Rodiano=rodiano, Twi'lek=twilek, Zabrak, Togruta, Mirialan, Nautolano, Ithoriano, Trandoshano, Duros, Sullustano, Bothan=bothanos, Chiss, Pau'an, Kaminoano, Geonosiano, Utapauano, Tion Medon, Boga, Cin Drallig, Jocasta Nu, Sifo-Dyas, Ima-Gun Di, Tera Sinube, Pong Krell, Quinlan Vos, Caleb Dume, Trace Martez, Rafa Martez, Lux Bonteri, Mina Bonteri, Riyo Chuchi, Orn Free Taa, Mas Amedda, Sly Moore, Ask Aak, Onaconda Farr, Lott Dod, Hevy, Dogma, Tup, Jesse, Kix, Hardcase, Wolffe, Gregor, Bly, Commander Fox=Comandante Fox, Thorn, Thire, Neyo, Gree, Bacara, Appo, Cut Lawquane, Ninety-Nine, Nala Se, Cid, Phee Genoa, Taka Jamoreesa, Ochi de Bestoon=Ochi, Beaumont Kin, Sinta Glacier, Ketsu Onyo, Fenn Rau, Tiber Saxon, Rook Kast, Kast, Azadi, Ryder Azadi, Minister Tua, Hask, Yogar Lyste, Vult Skerris, Konstantine, Tseebo, Iden Versio, Del Meeko, Gideon Hask, Shriv, Kaz Xiono, Yeager, Tam Ryvora, Neeku, Torra Doza, Kragan Gorr, Agente Tierny, Commander Pyre",
 5: "Darth Nihilus, Darth Sion, Darth Traya=Kreia, Exiliado, Bastila Shan, Carth Onasi, Canderous Ordo, HK-47, T3-M4, Jolee Bindo, Juhani, Mission Vao, Zaalbar, Atton Rand, Visas Marr, Mira, Hanharr, Bao-Dur, Mandalore, Malgus=Darth Malgus, Satele Shan, Vitiate=Valkorion, Exar Kun, Ulic Qel-Droma, Nomi Sunrider, Freedon Nadd, Marka Ragnos, Naga Sadow, Ajunta Pall, Tulak Hord, Darth Krayt, Cade Skywalker, Darth Caedus, Lumiya, Abeloth, Vergere, Kyp Durron, Corran Horn, Tenel Ka, Anakin Solo, Allana Solo, Vestara Khai, Natasi Daala, Gilad Pellaeon, Ysanne Isard, Garm Bel Iblis, Talon Karrde, Joruus C'baoth, Jorus C'baoth, Eli Vanto, Arihnda Pryce, Rae Sloane, Sinjir Rath Velus, Norra Wexley, Temmin Wexley=Snap Wexley, Jas Emari, Mr. Bones, Gallius Rax, Kazuda, Doctor Aphra=Aphra, BT-1, 0-0-0=Triple Cero, Sana Starros, Kirak Infil'a, Cylo, Karina, Tulon Voidgazer, Ajax Sigma, Kardue'sai'Malloc, Amanaman, Lumat, Paploo, Teebo, Logray, Chirpa, Kneesaa, Latara, Wicket Wystri Warrick, Charal, Cindel Towani, Kitster, Wald, Seek, Amee, Jira, Gasgano, Ody Mandrell, Ratts Tyerell, Aldar Beedo, Mawhonic, Ben Quadinaros, Teemto Pagalies, Fode, Beed, Gardulla, Ziro el Hutt=Ziro, Rotta, Jiliac, Durga, Grakkus, Grummgar, Bazine Netal, Sidon Ithano, Kaplan, Taslin Brance, Tallissan Lintra, Ello Asty, Goss Toowers, Larma D'Acy, Wrobie Tyce, Tallie, Pava, Tico Paige"
},
"pintor": {
 1: "Picasso=Pablo Picasso, Velázquez=Diego Velázquez, Goya=Francisco de Goya, Dalí=Salvador Dalí=Dali, Miró=Joan Miró, Van Gogh=Vincent van Gogh, Leonardo da Vinci=Da Vinci=Leonardo, Miguel Ángel=Michelangelo, Monet=Claude Monet, Rembrandt, Frida Kahlo=Frida, Sorolla=Joaquín Sorolla, El Greco=Greco, Murillo, Warhol=Andy Warhol, Botticelli, Rafael=Rafael Sanzio, Caravaggio, Klimt=Gustav Klimt, Munch=Edvard Munch",
 2: "Zurbarán, Rubens, Vermeer, Matisse, Cézanne=Cezanne, Renoir, Degas, Manet, Gauguin, Toulouse-Lautrec, Magritte, Kandinsky, Pollock=Jackson Pollock, Hopper=Edward Hopper, El Bosco=Bosco, Durero, Tiziano, Tintoretto, Giotto, Botero=Fernando Botero, Diego Rivera, Modigliani, Chagall, Mondrian, Basquiat, Banksy, Hockney=David Hockney, Rothko, Turner, Constable, Romero de Torres=Julio Romero de Torres, Zuloaga, Gutiérrez Solana=Solana, Tàpies=Tapies, Antonio Saura=Saura, Barceló=Miquel Barceló, Antonio López, Ribera=José de Ribera=Españoleto, Juan Gris, Remedios Varo, Maruja Mallo, Fortuny=Mariano Fortuny, Rusiñol, Ramón Casas, Paul Klee=Klee, Seurat, Pissarro, Sisley, Berthe Morisot, Delacroix, Ingres, David=Jacques-Louis David, Courbet, Millet, Watteau, Fragonard, Boucher, Bruegel=Brueghel=Pieter Bruegel, Van Eyck=Jan van Eyck, Van Dyck, Frans Hals, Holbein, Lucian Freud, Francis Bacon, Roy Lichtenstein=Lichtenstein, Keith Haring, Georgia O'Keeffe, Schiele=Egon Schiele, Hokusai, Tamara de Lempicka, Fra Angelico, Piero della Francesca, Mantegna, Masaccio, Bellini, Canaletto, Tiepolo, Arcimboldo, Artemisia Gentileschi, Sofonisba Anguissola, Vigée Le Brun, Rosa Bonheur, Mary Cassatt",
 3: "María Blanchard, Regoyos=Darío de Regoyos, Eduardo Rosales=Rosales, Federico de Madrazo=Madrazo, Vicente López, Luis Meléndez, Sánchez Coello, Pantoja de la Cruz, Alonso Cano, Valdés Leal, Ribalta, Pedro Berruguete=Berruguete, Juan de Juanes, Luis de Morales, Carreño de Miranda, Claudio Coello, Mengs, Bayeu=Francisco Bayeu, Luis Paret, Esquivel, Vicente Masip, Joaquín Mir, Isidre Nonell=Nonell, Anglada Camarasa, Vázquez Díaz, Óscar Domínguez, Esteban Vicente, Manolo Millares=Millares, Rafael Canogar, Luis Feito, Manuel Rivera, Pablo Palazuelo, Equipo Crónica, Eduardo Arroyo, Luis Gordillo, Guillermo Pérez Villalta, Juan Genovés, Rafael Zabaleta, Godofredo Ortega Muñoz, Cristóbal Toral, Ouka Leele, Dis Berlin, Isabel Quintanilla, Amalia Avia, María Moreno, Carmen Laffón, Ángeles Santos, Delhy Tejero, Menchu Gal, Juana Francés, Ramón Gaya, Darío Villalba, José Guerrero, Fernando Zóbel, Gustavo Torner, Gerardo Rueda, Antoni Clavé, Modest Cuixart, Joan Ponç, Joaquín Torres García, Wifredo Lam, Rufino Tamayo, José Clemente Orozco=Orozco, Siqueiros, Leonora Carrington, Roberto Matta, Oswaldo Guayasamín=Guayasamín, Xul Solar, Quinquela Martín, Antonio Berni, Tarsila do Amaral, Cándido Portinari, Marc Chagall, Joan Mitchell, Willem de Kooning=De Kooning, Mark Rothko, Barnett Newman, Clyfford Still, Franz Kline, Robert Motherwell, Helen Frankenthaler, Cy Twombly, Jasper Johns, Robert Rauschenberg, Gerhard Richter, Anselm Kiefer, Georg Baselitz, Sigmar Polke, Max Ernst, Yves Tanguy, René Magritte, Giorgio de Chirico, Paul Delvaux, André Derain, Maurice de Vlaminck, Raoul Dufy, Georges Braque=Braque, Fernand Léger, Robert Delaunay, Sonia Delaunay, Kazimir Malévich=Malévich, Rodchenko, El Lissitzky, Natalia Goncharova, Franz Marc, August Macke, Ernst Ludwig Kirchner, Emil Nolde, Otto Dix, George Grosz, Max Beckmann, Kokoschka, Alfons Mucha=Mucha, Odilon Redon, Gustave Moreau, Puvis de Chavannes, Henri Rousseau=el Aduanero Rousseau, Bonnard, Vuillard, Paul Signac=Signac, Caillebotte, Bazille, Corot, Daubigny, Théodore Rousseau, Géricault, Chassériau, Bouguereau, Cabanel, Gérôme, Meissonier, Dante Gabriel Rossetti=Rossetti, Millais, Burne-Jones, Waterhouse, William Blake, Gainsborough, Reynolds, Hogarth, Stubbs, Whistler, Sargent=John Singer Sargent, Winslow Homer, Norman Rockwell, Grant Wood, Wyeth=Andrew Wyeth, Kehinde Wiley, Yayoi Kusama=Kusama, Takashi Murakami, Ai Weiwei, Hiroshige, Utamaro",
 4: "Juan de Flandes, Fernando Gallego, Bartolomé Bermejo, Jaume Huguet, Lluís Dalmau, Bernat Martorell, Jaume Serra, Ferrer Bassa, Nicolás Francés, Yáñez de la Almedina, Hernando de Llanos, Pedro Machuca, Alejo Fernández, Pedro de Campaña, Juan Fernández de Navarrete=el Mudo, Luis Tristán, Juan Bautista Maíno=Maíno, Juan van der Hamen, Juan Sánchez Cotán=Sánchez Cotán, Antonio de Pereda, Francisco Pacheco, Francisco Herrera el Viejo, Juan del Castillo, Juan Bautista Martínez del Mazo, Juan de Pareja, Fray Juan Rizi, Francisco Rizi, José Antolínez, Mateo Cerezo, Juan de Arellano, Antonio Palomino, Acisclo Antonio Palomino, Miguel Jacinto Meléndez, Antonio González Velázquez, Mariano Salvador Maella=Maella, Agustín Esteve, Asensio Julià, Leonardo Alenza, Eugenio Lucas, Valeriano Bécquer, Jenaro Pérez Villaamil, Carlos de Haes, Martín Rico, Raimundo de Madrazo, Antonio Gisbert, Francisco Pradilla=Pradilla, José Casado del Alisal, José Moreno Carbonero, Ulpiano Checa, José Villegas Cordero, Vicente Palmaroli, Ignacio Pinazo, Emilio Sala, Cecilio Pla, Aureliano de Beruete, Agustín Riancho, Eduardo Chicharro, Fernando Álvarez de Sotomayor, Gonzalo Bilbao, Joaquín Vaquero Palacios, Hermenegildo Anglada Camarasa, Francisco Iturrino, Juan de Echevarría, Aurelio Arteta, Antonio de Guezala, Gustavo de Maeztu, Valentín de Zubiaurre, Ramón de Zubiaurre, Elías Salaverría, Juan Luis Vassallo, Néstor de la Torre=Néstor, José Aguiar, Manuel Ángeles Ortiz, Ismael González de la Serna, Francisco Bores, Joaquín Peinado, Hernando Viñes, Gregorio Prieto, José Moreno Villa, Victorina Durán, Rosario de Velasco, Marisa Roësset, Juana Francés, Esther Boix, Carmen Calvo, Soledad Sevilla, Eva Lootz, Susana Solano, Cristina Iglesias, Elena Asins, Esperanza Parada, Menchu Lamas, Antón Patiño, Antón Lamazares, Francisco Leiro, Urbano Lugrís, Laxeiro, Seoane=Luis Seoane, Castelao, Colmeiro, Arturo Souto, Manuel Torres, Carlos Maside",
 5: "Pere Serra, Lluís Borrassà, Joan Reixach, Jacomart, Rodrigo de Osona, Paolo de San Leocadio, Pedro de Córdoba, Bartolomé de Cárdenas, Diego de la Cruz, Maestro de Sopetrán, Maestro de Flémalle, Robert Campin, Rogier van der Weyden=Van der Weyden, Hans Memling=Memling, Hugo van der Goes, Dirk Bouts, Gerard David, Quentin Massys, Joachim Patinir=Patinir, Lucas Cranach=Cranach, Albrecht Altdorfer, Hans Baldung Grien, Matthias Grünewald, Lucas van Leyden, Jan Gossaert, Joos van Cleve, Pieter Aertsen, Joachim Beuckelaer, Jan Brueghel el Viejo, Clara Peeters, Frans Snyders, Jacob Jordaens=Jordaens, David Teniers, Adriaen Brouwer, Jan Steen, Pieter de Hooch, Gerard ter Borch, Gabriel Metsu, Carel Fabritius, Jacob van Ruisdael, Meindert Hobbema, Aelbert Cuyp, Judith Leyster, Rachel Ruysch, Willem Kalf, Pieter Claesz, Adriaen Coorte, Cimabue, Duccio, Simone Martini, Ambrogio Lorenzetti, Pietro Lorenzetti, Paolo Uccello, Filippo Lippi, Filippino Lippi, Benozzo Gozzoli, Domenico Ghirlandaio, Perugino, Pinturicchio, Luca Signorelli, Andrea del Sarto, Pontormo, Bronzino, Rosso Fiorentino, Parmigianino, Correggio, Giorgione, Lorenzo Lotto, Veronés=Paolo Veronese, Annibale Carracci, Guido Reni, Guercino, Domenichino, Orazio Gentileschi, Luca Giordano=Lucas Jordán, Salvator Rosa, Pietro da Cortona, Francesco Guardi, Bernardo Bellotto, Rosalba Carriera, Giovanni Battista Piranesi=Piranesi, Nicolas Poussin=Poussin, Claudio de Lorena=Claude Lorrain, Georges de La Tour, Philippe de Champaigne, Simon Vouet, Hyacinthe Rigaud, Chardin, Greuze, Hubert Robert, Élisabeth Vigée Le Brun, Anne-Louis Girodet, Antoine-Jean Gros, François Gérard, Paul Delaroche, Thomas Couture, Caspar David Friedrich=Friedrich, Philipp Otto Runge, Arnold Böcklin, Adolph Menzel, Max Liebermann, Lovis Corinth, Franz von Stuck, Ferdinand Hodler, Akseli Gallen-Kallela, Ilya Repin=Repin, Iván Aivazovski, Isaac Levitan, Valentín Serov, Mijaíl Vrúbel, Vasili Vereshchaguin"
},
"juego_patio": {
 1: "pilla pilla=pillapilla=pillar=tú la llevas=la pilla=la llevas=pilla, escondite=el escondite=esconderite=jugar al escondite, comba=saltar a la comba=la comba=cuerda=saltar a la cuerda, rayuela=la rayuela, canicas=bolas=las canicas, peonza=trompo=peonzas, polis y cacos=policías y ladrones=polis y ladrones=polis cacos, pañuelo=el pañuelo, tula=la tula, chapas=las chapas, goma=gomas=la goma=elástico=el elástico, balón prisionero=brilé=matar=el matar=balón tiro, fútbol=futbol, escondite inglés=un dos tres pollito inglés=pollito inglés=un dos tres escondite inglés, corro de la patata=el corro de la patata=corro, gallinita ciega=gallina ciega=la gallinita ciega, teléfono escacharrado=teléfono roto=el teléfono, churro media manga mangotero=churro va=churro=pídola, pies quietos=pies quietos pies",
 2: "baloncesto=basket, cromos, tazos, yoyó=yoyo, diábolo, palmas=juego de palmas=juegos de palmas, chocolate inglés, lobo=el lobo=lobo feroz, zapatilla por detrás=la zapatilla por detrás=a la zapatilla por detrás, el patio de mi casa, en la calle 24=en la calle veinticuatro, al pasar la barca, el cocherito leré=cocherito leré, la silla=sillas musicales=juego de la silla, la cadena=cadeneta, tócame tú, congelados=pilla congelado=congelado=stop, pilla de colores=colores=el de colores, bote bote=bote=bote botero, bandera=robar la bandera=la bandera, rescate=el rescate, pinto pinto gorgorito, piedra papel tijera=piedra papel o tijera, tres en raya, chinos=los chinos, prendas=las prendas, tabas, aro=el aro, zancos, carrera de sacos, pídola, pase misí pase misá, el burro=burro, rueda rueda, sardinas=la sardina, el cementerio, frontón, pelota=jugar a la pelota, papás y mamás=a las casitas=casitas=a papás y mamás, muñecas, tierra mar y aire=mar y tierra=tierra mar, ratón que te pilla el gato=el gato y el ratón=gato y ratón, cuatro esquinas=las cuatro esquinas, veo veo, sillita de la reina, rondas, el pistolero, pilla pilla de casa=casa, tú la llevas en cadena, carreras, beso verdad o atrevimiento=verdad o atrevimiento=verdad o reto=beso verdad o consecuencia, mate, a la una la mula=a la una salta la mula, saltar el potro",
 3: "truque=truquemé=xarranca=charranca=tejo=avión, el tejo, que llueva que llueva, la gallina papanata, el pañuelito=pañuelo de colores, antón pirulero, el juego del calientaguas=frío o caliente=caliente caliente=frío frío, quema=la quema=quemado=quemados, cortahílos=corta hilos, bolos, chito=la chita=chita, tanga, rana=la rana, chapas de ciclistas=chapas de la vuelta, cartas pokémon, tazos de matutano, trompo con cuerda, el rey manda=simón dice=Simón dice, el pilla pilla de los zombis=zombis=zombie, el ratón y el gato, la soga=tira y afloja=tirar de la cuerda=tira de la cuerda, la cucaña, a la pata coja=pata coja, el látigo, bote botero, la gallinita, ronda de san Miguel, la reina de los mares=soy la reina de los mares, el patio de mi casa es particular, tengo una muñeca vestida de azul, el cocherito, al corro de la patata, jugar a la goma, la pared, contra la pared=pared, pared y frontón",
 4: "la píndola, la tuta, el tángano, la billarda=billarda, el marro=marro, la pina, la estornija, el calvo, la calva, la herradura, el clavo, los alfileres, la cuerda doble, doble comba, la pita, tres navíos en el mar, la barca, burro largo, chinchimonete, la lima=a la lima y al limón, las cuatro esquinitas, a las tiendas=tiendas, la piola, el gua=gua, hoyete, la petanca, pelota mano, tres en línea, cuatro en raya, el ahorcado, stop palabras=stop de palabras=basta, barcos=hundir la flota",
 5: "el higuí, luz verde luz roja=luz roja luz verde, kinito, chorro morro"
},
"ciudad_galicia": {
 1: "A Coruña=La Coruña=Coruña=Coruna, Vigo, Santiago de Compostela=Santiago=Compostela, Ourense=Orense, Lugo, Pontevedra, Ferrol=El Ferrol, Sanxenxo=Sangenjo, Vilagarcía de Arousa=Villagarcía de Arosa=Vilagarcía=Villagarcía, Cambados, Baiona=Bayona, O Grove=El Grove, Combarro, Ribadeo, Betanzos, Finisterre=Fisterra, Padrón, Monforte de Lemos=Monforte",
 2: "Carballo, Arteixo, Oleiros, Narón, Viveiro=Vivero, Foz, Burela, Sarria, Verín, O Barco de Valdeorras=El Barco de Valdeorras=O Barco=El Barco, Ribadavia, Allariz, Celanova, Xinzo de Limia=Ginzo de Limia, Lalín, Silleda, A Estrada=La Estrada, Noia=Noya, Muros, Muxía, Camariñas, Malpica=Malpica de Bergantiños, Cee, Corcubión, Ribeira=Santa Uxía de Ribeira, Boiro, A Pobra do Caramiñal=Puebla del Caramiñal, Rianxo=Rianjo, Cangas=Cangas do Morrazo, Moaña, Bueu, Marín, Poio, Redondela, O Porriño=Porriño, Tui=Tuy, A Guarda=La Guardia, Ponteareas, Mondariz, Salvaterra de Miño, Mos, Nigrán, Gondomar, Vilalba=Villalba, Mondoñedo, Chantada, Melide, Arzúa, Ordes, Culleredo, Cambre, Ames, Teo, Ortigueira, Cedeira, Pontedeume=Puentedeume, Miño, Sada, As Pontes=As Pontes de García Rodríguez=Puentes de García Rodríguez, Negreira, Vimianzo, Laxe, Caldas de Reis=Caldas de Rey, O Carballiño=Carballino, Portonovo, Isla de Arousa=A Illa de Arousa=Illa de Arousa, Vilanova de Arousa, Portomarín, O Cebreiro=Cebreiro=Pedrafita do Cebreiro, Samos, Triacastela, Palas de Rei, Meaño, Catoira, Maceda, Quiroga, Burgo, A Rúa, Viana do Bolo",
 3: "Santa Comba, Ponteceso, Corme, Cabana de Bergantiños, Coristanco, Zas, Dumbría, Mazaricos, Carnota, Outes, Lousame, Brión, Rois, Dodro, Val do Dubra, Trazo, Tordoia, Oroso, Frades, Mesía, Curtis, Sobrado, Toques, Santiso, Touro, Boimorto, Vedra, Boqueixón, Abegondo, Bergondo, Carral, Cerceda, Laracha=A Laracha, Paderne, Coirós, Oza-Cesuras, Aranga, Irixoa, Monfero, Vilarmaior, Vilasantar, Cabanas, A Capela, As Somozas, Moeche, San Sadurniño, Valdoviño, Cerdido, Mañón, Cariño, Neda, Fene, Mugardos, Ares, Porto do Son, Pobra de Trives=A Pobra de Trives=Trives, Castro Caldelas, Pereiro de Aguiar, Barbadás, San Cibrao das Viñas, Bande, Lobios, Entrimo, Muíños, Calvos de Randín, Baltar, Os Blancos, Sarreaus, Vilar de Barrio, Xunqueira de Ambía, Xunqueira de Espadanedo, Baños de Molgas, Montederramo, Parada de Sil, Nogueira de Ramuín, Esgos, Coles, Amoeiro, Vilamarín, San Cristovo de Cea=Cea, Piñor, O Irixo, Boborás, Leiro, Beade, Carballeda de Avia, Melón, Avión, Cortegada, Arnoia, Castrelo de Miño, Cenlle, Toén, Pontedeva, Padrenda, Quintela de Leirado, Cartelle, Ramirás, Porqueira, Rairiz de Veiga, Sandiás, Vilar de Santos, Trasmiras, Laza, Castrelo do Val, Monterrei, Oímbra, Cualedro, Vilardevós, Riós, A Gudiña=La Gudiña, A Mezquita, Vilariño de Conso, Chandrexa de Queixa, Manzaneda, Larouco, Petín, Rubiá, Carballeda de Valdeorras, Vilamartín de Valdeorras, O Bolo, A Veiga, Becerreá, Cervo, Xove, Alfoz, Meira, A Fonsagrada=Fonsagrada, Navia de Suarna, Cervantes, O Saviñao, Sober, Pantón, Guitiriz, Begonte, Rábade, Outeiro de Rei, Castro de Rei, Antas de Ulla, Láncara, Baralla, Taboada, Ribas de Sil, Pol, Ribeira de Piquín, Baleira, Negueira de Muñiz, As Nogais, Folgoso do Courel=O Courel, Bóveda, O Incio, A Pobra do Brollón, Carballedo, Monterroso, Friol, Guntín, O Corgo, Castroverde, Barreiros, Trabada, A Pontenova, Riotorto, Lourenzá, Abadín, Muras, Ourol, O Vicedo, O Valadouro, Xermade, Cospeito, Pastoriza",
 4: "Agolada, Rodeiro, Dozón, Vila de Cruces, Forcarei, Cerdedo-Cotobade, Cerdedo, Cotobade, A Lama, Ponte Caldelas, Fornelos de Montes, Pazos de Borbén, Soutomaior, Vilaboa, Covelo, A Cañiza, Crecente, Arbo, As Neves, Salceda de Caselas, Tomiño, Oia, O Rosal, Mondariz-Balneario, Moraña, Campo Lameiro, Barro, Portas, Valga, Pontecesures, Cuntis, Meis, Ribadumia, A Illa, Caión, Razo, Baldaio, Lira, Esteiro, Portosín, Palmeira, Aguiño, Corrubedo, Castiñeiras, Carril, Vilaxoán, San Vicente do Mar, Raxó, Aldán, Hío, Beluso, Cabo Home, Panxón, Ramallosa, Sabarís, Chapela, Teis, Bouzas, Coruxo, Canido, Arcade, Cesantes, Pontesampaio, Oleiros de Santa Cruz=Santa Cruz, Mera, Perillo, Sada de Fontán=Fontán, Lorbé, Covas, San Andrés de Teixido=Teixido=Santo André de Teixido, Espasante, Bares=Estaca de Bares, O Barqueiro, San Cibrao=San Ciprián, Rinlo, As Catedrais=Praia das Catedrais, Reinante, Celeiro, Covas de Viveiro, Lieiro, Cillero, Sargadelos, Portocelo",
 5: "Ponte Ulla, Ribadulla, Herbón, Iria Flavia, Rianxiño, Taragoña, Abanqueiro, Cespón, Lampón, Escarabote, Seixo, Monterreal, Mougás, Viladesuso, Santa María de Oia, Camposancos, Goián, Tabagón, Areas, Rebordáns, Pazos, Budiño, Torneiros, Atios, Ribadelouro, Chenlo, Cela, Vincios, Morgadáns, Peitieiros, Priegue, Camos, Patos, San Pedro da Ramallosa, Baredo, Burgo de Culleredo=O Burgo, Santa Cristina, Bastiagueiro, Dexo, Serantes, Liáns, Santa Marta de Ortigueira, Vilanova de Lourenzá, Ferreira do Valadouro, Ferreira, Merille, Xoibán, Vilaronte"
},
})
MANO.update({
"baile": {
 1: "salsa, flamenco, tango, vals, bachata, reguetón=reggaeton=reggaetón, ballet=danza clásica, sevillanas, merengue, hip hop=hip-hop, breakdance=break dance=break, jota, swing, chachachá=cha cha chá, zumba, twerking=twerk, pasodoble, rock and roll=rock'n'roll",
 2: "kizomba, cumbia, samba, rumba, mambo, lambada, macarena=la macarena, danza del vientre=danza oriental=belly dance, claqué=tap=tap dance, contemporáneo=danza contemporánea, jazz=jazz dance, danza moderna, funky, street dance=baile urbano=danza urbana, dancehall, voguing=vogue, shuffle, moonwalk, robot=el robot, sardana, muiñeira, chotis, fandango, bulerías, alegrías, soleá, tanguillos, rumba flamenca, tango argentino, foxtrot, quickstep, polka, mazurca, charlestón=charleston, lindy hop, boogie woogie, twist, jive, conga, polonesa, minueto, can can=cancán, haka, danza del vientre egipcia, bailes de salón=baile de salón, baile latino, pole dance, danza irlandesa, aurresku, muñeira, isa, sevillana, paso doble, hula=hula hula, axé, forró, perreo, popping, locking, krump, electro dance=tecktonik, jumpstyle, sirtaki, kuduro, tektonik, line dance=baile en línea",
 3: "tango finlandés, milonga, vals vienés, vals inglés, rumba cubana, son cubano=son, danzón, chotis madrileño, seguidillas=seguiriyas, malagueñas, verdiales, peteneras, farruca, garrotín, guajira, zapateado, jota aragonesa, jota navarra, jota valenciana, fandango de Huelva, rueda de casino=casino, salsa en línea, salsa cubana, bachata sensual, zouk, semba, kompa, tarantela, saltarello, polca, schottische, ländler, cueca, chacarera, zamba, joropo, marinera, huayno, landó, festejo, plena, bomba, punta, garífuna, reggae, ska, pogo, headbanging, slam, gogó=go-go, disco=música disco, hustle, mashed potato, madison, stroll, la yenka=yenka, el corro de la patata, sardana catalana, ball de bastons, ball pla, dansa, espata dantza, ezpatadantza, fandango vasco, arin-arin, trikitixa, pericote, xiringüelu, danza prima, baile vaqueiro, charrada, paloteo, picadillo, seguidilla manchega, bolero, isa canaria, folía, malagueña canaria, tajaraste, danza de las espadas, muñeiras, ribeirana, pandeirada, ballet clásico, ballet ruso, ballet contemporáneo, danza neoclásica, butoh, kathak, bharatanatyam, danza india, bollywood, kabuki, danza del león, danza del dragón, capoeira, frevo, maracatú, samba de gafieira, samba reggae, lundu, bossa nova, tango canyengue, tango salón, tango nuevo, west coast swing, east coast swing, balboa, shag, cakewalk, black bottom, shimmy, krumping, waacking, house dance, tutting, litefeet, footwork, jerkin, dougie, floss=el floss, dab, gangnam style",
 4: "contradanza, rigodón, cotillón, cuadrilla, gavota, pavana, gallarda, zarabanda, chacona, courante=corrente, allemande, giga, branle, bourrée, passepied, rigaudon, farandola, morris dance=danza morris, ceilidh, highland fling, sword dance, step dance, sean-nós, riverdance, clogging, square dance, contra dance, barn dance, two-step, cotton-eye joe, polka mexicana, jarabe tapatío, son jarocho, huapango, danza de los viejitos, danza del venado, conchero, cumbia sonidera, vallenato, mapalé, currulao, bambuco, pasillo, sanjuanito, saya, caporales, diablada, morenada, tinku, kullawa, llamerada, tobas, carnavalito, gato, malambo, escondido, chamamé, polca paraguaya, galopa, candombe, murga, cueca chilena, trote, sirilla, tamborito, punto guanacasteco, palo de mayo, merengue típico, bachata dominicana, salve, perico ripiao, rumba guaguancó=guaguancó, yambú, columbia, mozambique, pilón, changüí, mambo cubano, pachanga, boogaloo, bomba puertorriqueña, seis, aguinaldo, mazurka, krakowiak, oberek, kujawiak, hopak, kazachok, trepak, czardas=csárdás, verbunkos, hora, kolo, horo, syrtos, hasapiko, zeibekiko, tsamiko, kalamatianos, dabke, raqs sharqi, khaleegy, saidi, tanoura, derviches giróvagos, ahidous, gnawa, guedra, kizomba urbana, tarraxinha, coupé-décalé, azonto, gwara gwara, pantsula, gumboot, mapouka, ndombolo, soukous, sega, maloya, tamuré, siva, poi, otea, bon odori, eisa, nihon buyo, odissi, kuchipudi, manipuri, mohiniyattam, garba, dandiya, bhangra, lavani, kecak, legong, barong, cha-cha-cha cubano, ballroom, rumba de salón, samba de salón, paso doble de salón, tango de salón, vals lento, slow fox",
 5: "baile de la cachucha=cachucha, el vito, zorongo, tirana, polo, caña, jaleo, panaderos, boleras, jácara, zarambeque, guineo, villano, españoleta, folía de la Gomera, baile de las cintas, danza de los zancos, danza de la muerte, jota de Calanda, jota de la Dolores, rondalla, baile de la botella, baile de la escoba, contrapás, ball de gitanes, ball de diables, ball de cavallets, moixiganga, castells, xàquera vella, l'U=dansa de l'U, bolero mallorquín, mateixa, copeo, fandango de Ibiza, ball pagès, sa dansa, ingrata, dantza, axeri dantza, sagar dantza, kaxarranka, mutil dantza, makil dantza, zortziko, jauzi, soka-dantza, kontrapas, ingurutxo, baile de la rosca, danza de palos, paloteo de Yebra, danza de Ibio, picayos, pericotes, xota galega, maneo, foliada, carballesa, baile charro, ajechao, baile llano, rondeña, chacarrá, jota extremeña, perantón, sones de Huelva, fandango de Alosno, danza ritual de Anguiano, danza de los zancos de Anguiano, dance de Sena, troyano, danza prima asturiana, baile de cintas de Cantabria, pasacalles, pasodoble torero, cumbia villera, cumbia peruana, chicha, tecnocumbia, baile del perrito, payaso de rodeo, caballo dorado, quebradita, pasito duranguense, tribal guarachero, dembow, champeta, salsa choke, guaracha, chucu chucu, mbalax, sabar, sunu, kpanlogo, adowa, agbadza, ewe, makossa, bikutsi, kwassa kwassa, marrabenta, kuduro angolano, semba angolano, funaná, batuque, coladeira, mazurca de Cabo Verde, morna, tabanka, polca neoclásica, vals jota, schuhplattler, zwiefacher, landler, polska, hambo, springar, halling, pols, reel, jig, hornpipe, strathspey, kathakali, yangge, buyeo, salpuri, ganggangsullae, apsara, ram vong, fon lep, ramwong, tinikling, cariñosa, singkil, sayaw sa bangko, joget, zapin, saman, tor-tor, jaipong, kecak balinés, haka maorí, siva samoa, fa'ataupati, meke, tapu, corroboree, sun dance=danza del sol, danza de la lluvia, powwow, danza de la hierba, danza de los aros, ghost dance=danza de los espíritus"
},
"marca_coche": {
 1: "Seat=SEAT, Renault, Peugeot, Citroën=Citroen, Ford, Volkswagen=VW, Toyota, BMW, Mercedes=Mercedes-Benz=Mercedes Benz, Audi, Ferrari, Opel, Fiat, Tesla, Kia, Hyundai, Nissan, Dacia, Lamborghini, Porsche",
 2: "Cupra, Skoda=Škoda, Mazda, Honda, Volvo, Mini, Jeep, Land Rover, Range Rover, Jaguar, Alfa Romeo, Lancia, Maserati, Bugatti, Bentley, Rolls-Royce=Rolls Royce, Aston Martin, McLaren, Lexus, Suzuki, Mitsubishi, Subaru, Chevrolet, Cadillac, Dodge, Chrysler, Lotus, DS=DS Automobiles, Smart, BYD, MG, Lada, Saab, Rover, Abarth, Pagani, Koenigsegg, Infiniti, Polestar, Lynk & Co=Lynk and Co=Lynk, Ssangyong=SsangYong=KGM, Tata, Hummer, Pontiac, Buick, GMC, Lincoln, Ram, Mahindra, Isuzu, Daewoo, Datsun, Talbot, Simca, Austin, Morris, Triumph, Trabant, DeLorean, Omoda, Jaecoo, Ebro, Xpeng, NIO, Leapmotor, Geely, Chery, Great Wall, DR, Microcar, Aixam, Ligier, Alpine, Genesis, Acura, Rivian, Lucid",
 3: "Spyker, Rimac, Pininfarina, Hispano Suiza=Hispano-Suiza, Pegaso, Santana=Santana Motor, Barreiros, Authi, Biscúter=Biscuter, Tramontana, GTA Spano, Hurtan, Comarth, Alfa, Iso Rivolta, De Tomaso, Autobianchi, Innocenti, Zastava, Yugo, Moskvitch, Volga, GAZ, UAZ, ZIL, Wartburg, Tatra, Aro, Proton, Perodua, Holden, Vauxhall, Hillman, Sunbeam, Humber, Riley, Wolseley, MG Rover, TVR, Caterham, Morgan, Ariel, Noble, Ginetta, Westfield, Radical, BAC, Lister, Bristol, AC=AC Cars, Jensen, Reliant, Hongqi, Dongfeng, SAIC, Changan, JAC, BAIC, GAC, Haval, Wey, Ora, Zeekr, Voyah, Aiways, Li Auto, Xiaomi, Avatr, Denza, Fisker, Faraday Future, Lordstown, Karma, Saleen, Shelby, SSC, Hennessey, Plymouth, Oldsmobile, Mercury, Studebaker, Packard, Hudson, Nash, AMC, Tucker, Duesenberg, Cord, Auburn, Pierce-Arrow, Scion, Saturn, Maybach, Wiesmann, Borgward, NSU, DKW, Horch, Wanderer, Auto Union, Gumpert, Apollo, Artega, Alpina, Brabus, AMG=Mercedes-AMG, Ruf, Panhard, Matra, Venturi, Facel Vega, Delahaye, Delage, Hotchkiss, W Motors, Lykan, Vencer, Donkervoort, DAF, Piaggio, Maruti Suzuki=Maruti, Hindustan, Premier, Daihatsu, Mitsuoka, Eunos, Autozam",
 4: "Elio, Aptera, Arcimoto, Bollinger, Canoo, Vinfast=VinFast, Togg, Ineos, Rossion, Mosler, Panoz, Vector, Falcon, Devel, Zenvo, Laraki, Ascari, Keating, Arash, Trion, Czinger, GTA, Abadal, Elizalde, Ricart, Euskalduna, Nacional Pescara, David=Automóviles David, Loryc, Eucort, Imperia, Kapi, Clúa, Ayats, Barreiros Dodge, Avia, Iveco, MAN, Scania, DAF, Mack, Kenworth, Peterbilt, Freightliner, Navistar, Hino, Ural, Kamaz, BelAZ, Eicher, Force Motors, Ashok Leyland, Wuling, Baojun, Roewe, Maxus, Foton, JMC, Brilliance, Lifan, Zotye, Haima, Hawtai, Landwind, FAW, Bestune, Neta, IM Motors, HiPhi, Yangwang, Fangchengbao, Deepal, Exeed, Jetour, Tank, Isetta, Messerschmitt, Heinkel, Goggomobil, Fuldamobil, Zündapp, Vespa 400, Bond, Peel, Reliant Robin, Sinclair C5",
 5: "Hispano Aleman, Motor Ibérica, Sava, Enasa, PTV, Voisin, Mathis, Rosengart, Amilcar, Salmson, Talbot-Lago, Chenard-Walcker, Berliet, Unic, Lorraine-Dietrich, Darracq, De Dion-Bouton, Panhard et Levassor, Isotta Fraschini, Itala, Ceirano, OM, Bianchi, Cisitalia, Siata, Moretti, Bizzarrini, ATS, Stanguellini, Osca, Nardi, Ferves, Fornasari, Giotti Line, Mazzanti, Bolwell, Elfin, FPV, HSV, Tickford, Melkus, IFA, Barkas, Framo, EMW, Velorex, Aero, Praga, Walter, Jawa, Polski Fiat, FSO, FSM, Syrena, Warszawa, ZAZ, Zaporozhets, Tavria, LuAZ, IZh, RAF, PAZ, Aurus, Marussia, Oltcit, Rába, Ikarus, Csepel, Pobeda, Chaika, Asia Motors, Timor, Bufori, Inokom, Esemka, Iran Khodro, Saipa, Kandi, Moke, Gurgel, Puma=Puma GT, Troller, IKA, Bremach"
},
"cancion_sanz": {
 1: "Corazón partío=Corazón partido=Corazon partio, Amiga mía=Amiga mia, Mi persona favorita, Looking for Paradise, La tortura, Te lo agradezco pero no, Pisando fuerte, Y si fuera ella, Cuando nadie me ve, No es lo mismo, Lo ves, Quisiera ser",
 2: "Hoy llueve hoy duele, Mi soledad y yo, Los dos cogidos de la mano, El alma al aire, Si tú me miras=Si tu me miras, Siempre es de noche, Aquello que me diste, Llega llegó soledad, Regálame la silla donde te esperé=Regálame la silla, Labana, Desde cuándo=Desde cuando, Nuestro amor será leyenda, No me compares, Se vende, A la primera persona, Enséñame tus manos, No tengo nada, Si hay Dios, Quiero morir en tu veneno, La fuerza del corazón, Viviendo deprisa, Se le apagó la luz, Cómo te echo de menos, Mi marciana, Deja que te bese, Un zombie a la intemperie=Un zombi a la intemperie, Y solo se me ocurre amarte=Y sólo se me ocurre amarte, Tú no tienes alma, Ese último momento, Hay un universo de pequeñas cosas, Lo que fui es lo que soy, Tu letra podré acariciar, Todo sigue igual, La música no se toca, A que no me dejas, Si no te quisiera, Una noche, Me iré, Eso, Correcaminos",
 3: "Try to Save Your Song, Sandy a orilla do mar, Toca para mí, Duelo al amanecer, Completamente loca, Es el amor, He sido tan feliz contigo, Hicimos un trato, Al olvido, Tiene que ser pecado, Donde convergemos, La peleíta=La peleita, En la planta de tus pies, Lola Soledad",
 4: "Yo hice llorar hasta a los ángeles, Llamando a la mujer araña, Camino de rosas, Y ya te quería, Capitán Tapón, El silencio de los cuervos, Pero tú, Back in the City, Contigo, Iba, Viviendo de prisa, Lo que fui",
 5: "Silencio, Para que me quieras, La margarita dijo no, Palmeras en el jardín, Hoy no me siento bien, El vino de tu boca, Mares de miel, Bio"
},
"dragon_ball": {
 1: "Goku=Son Goku=Kakarot=Kakaroto=Songoku, Vegeta, Bulma, Krilin=Krillin, Piccolo=Picolo, Gohan=Son Gohan, Goten=Son Goten, Trunks, Freezer=Frieza=Freeza, Cell, Majin Buu=Buu=Bu=Majin Bu, Mutenroshi=Muten Roshi=Maestro Roshi=Tortuga Duende, Chichi=Milk, Shenron=Shenlong=Sheng Long, Yamcha",
 2: "Ten Shin Han=Tenshinhan=Tien, Chaos=Chaoz=Chiaotzu, Beerus=Bills=Lord Beerus, Whis, Broly, Raditz, Nappa, Mr. Satán=Mister Satán=Satán=Hercule, Videl, Pan, Bra=Bulla, Androide 18=C18=número 18=A18, Androide 17=C17=número 17=A17, Androide 16=C16=número 16, Androide 19=C19, Androide 20=Dr. Gero=Doctor Gero, Kaio-sama=Kaiosama=Rey Kai=Kaio del Norte, Dende, Kami-sama=Kami Sama=Kami, Mr. Popo=Popo, Karin=Maestro Karin, Yajirobai=Yajirobe, Oolong=Ulong, Puar, Lunch=Launch, Bardock, Rey Vegeta, Zarbon, Dodoria, Ginyu=Capitán Ginyu=Fuerzas Especiales Ginyu, Recoome, Burter, Jeice, Guldo, Cooler, King Cold=Rey Cold, Babidi, Dabura, Supremo Kaio=Kaioshin=Kaio Shin, Kibito, Gotenks, Vegetto=Vegito, Gogeta, Uub=Oob, Zamasu, Goku Black=Black Goku, Hit, Jiren, Toppo, Cabba, Kale, Caulifla, Kefla, Zeno=Zen-Oh=Zeno Sama, Gran Sacerdote=Daishinkan, Champa, Vados, Gyuma=Ox-Satán=Rey Gyuma=Ox King, Pilaf=Emperador Pilaf, Mai, Shu, Comandante Red=Red Ribbon=Patrulla Roja, General Blue, Tao Pai Pai, Uranai Baba=Baba, Upa, Bora, Arale, Gine, Marron, Pikkon, Gran Kaio, Janemba, Baby, Super 17, Omega Shenron=Li Shenron, Garlic Jr, Turles=Tullece, Slug=Lord Slug, Bojack, Majin Vegeta, Gohan del futuro, Trunks del futuro, Dr. Brief=Doctor Brief, Porunga, Nail, Gurú=Saichoro, Moro, Granola, Gamma 1, Gamma 2, Paragus, Kid Buu=Buu pequeño, Super Buu, Fat Buu=Buu gordo, Cell Jr., Androide 13, Jaco, Cheelai, Tapion, Hildegarn",
 3: "Nam, Ranfan, Bacterian, Giran, Jackie Chun, Tambourine, Cymbal, Drum, Piano, General White, Coronel Silver, Sargento Metálico, Androide 8=Octavio=Número 8, Murasaki=Ninja Murasaki, General Copper, Black=Ayudante Black, Shen, Pansy, Suno, Fantasma, Akkuman, Drácula Man, Hombre invisible, Momia, Spopovich, Yamu, Pui Pui, Yakon, Bee, Evil Buu, Viejo Kaioshin=Viejo Supremo Kaio, Gregory, Bubbles, Enma=Rey Enma, Goz, Mez, Paikuhan, Olibu, Appule, Cui, Zangya, Bujin, Bido, Kogu, Salza, Neiz, Dore, Metal Cooler=Cooler metálico, Doctor Wheelo, Kishime, Misokatsun, Nicky, Ginger, Sansho, Androide 14, Androide 15, Fasha, Tora, Borgos, Shugesh, Toteppo, Tarble, Gure, Abo, Kado, Frost, Botamo, Magetta, Belmod, Marcarita, Vermoud, Mosco, Quitela, Sidra, Rumsshi, Liquiir, Heles, Ribrianne, Dyspo, Basil, Lavender, Bergamo, Gowasu, Zamasu fusión=Zamasu fusionado, Sorbet, Magenta, Carmine, Dr. Hedo, Cell Max, Gas, Elec, Oil, Maki, Hachiyack, Lemo, Glorio, Gomah, Degesu, Panzy, Neva, Arinsu, Tamagami, Majin Kuu, Majin Duu, Doctor Myuu=Dr. Myuu, Giru, Rilldo=General Rilldo, Sugoro, Luud, Natt, Dolltaki, Para Para, Ledgic, Eis Shenron, Nuova Shenron, Haze Shenron, Rage Shenron, Oceanus Shenron, Naturon Shenron, Syn Shenron",
 4: "Arale Norimaki, Senbei Norimaki, Gatchan, Obotchaman, General Rilldo, Bon Para, Sheila, Don Kee, Zoonama, Mutchy Mutchy, Gill, Tsuno, Cargo, Katas, Muri, Medamatcha, Angila, Wings, Kakunsa, Rozie, Ganos, Prum, Hop, Shosa, Napapa, Murichim, Majora, Dercori, Saonel, Pirina, Zirloin, Zarbuto, Rabanra, Brianne de Chateau, Sanka Coy, Monna, Hermila, Obuni, Jimeze, Kettol, Koitsukai, Cocotte, Kahseral, Tupper, Zoiray, Vikal, Kunshi, Iwne, Arack, Khai, Cus, Kusu, Marba, Korn, Pell, Fuwa, Zuno, Kibitoshin",
 5: "Mr. Shu, Androide 21, Hasky, Haski, Gokua, Hoi, Minotia, Gyumao, Snow, Tights, Lilibeu, Ribet, Biarra, Koko, Hanasia, Kikono, Berryblue, Hirudegarn, Dr. Lychee, Hatchhyack, Gravy, Mechikabura, Towa, Fu, Chronoa, Xeno Goku, Goku Xeno, Kanba, Cumber, Hearts"
},
"forma_nino": {
 1: "crío=crio, chaval, nene, peque, chiquillo, chico, niñito=niño pequeño, mocoso, enano, bebé=bebe, chavalín=chavalin, pequeño, hijo, menor, criatura",
 2: "churumbel, retoño, renacuajo, chavea, zagal, guaje, txiki, rapaz, chiquitín=chiquitin, infante, muchacho, muchachito, chavalito, pibe, chamaco, escuincle, chamo, guagua, botija, cipote, patojo, carajito, morro, chavo, güila, gurí, pelado, cabro chico, pelao, párvulo=parvulo, nano, nen, xiquet, chiquito, chiquilín, mozalbete, mozo, mocosillo, mico, monicaco, pitufo, rorro, mamoncete, trasto, diablillo, pequeñajo, enanito, mequetrefe, angelito, querubín, chinorri, chinorris, cachorro, peque de la casa, benjamín, pequeñín=pequeñin, nenuco, neno, rapacín, pipiolo, niñato, granuja, pillo, pillastre, pilluelo, golfillo, renacuajillo",
 3: "menudo, mocito, mutiko, chiquitito, chiquirritín, cativo, rapaciño, rapazuelo, zagalillo, zagalico, zagalejo, mozuelo, galopín, bribonzuelo, pícaro, muchachuelo, chavalillo, chiquet, chiquete, quitxalla, mainada, menut, petit, ume, umea, haurra, pequeñuelo, criaturita, bebito, chiquilicuatre, mamón, mamoncillo, lechón, retaco, pituso, chicote, chacho, neñu, neñín, guaxe, nenín, txikito, marrec, vailet, xicotet, pipiolillo, mocosete, culicagado, chibolo, chilpayate, guambra, huahua, chango, huerco, cipotillo, chigüín, gurisito, botijita, guagüita, morrito, chamaquito, escuincla, chiquillería",
 4: "rapazote, zagalón, cagón, meón, lloricas, llorón, piojo, pulga, renacuajete, chiquituco, chiquetito, chiquitajo, chiquilla, chisgarabís, zangolotino, imberbe, lactante, recién nacido, neonato, chaborra, chavó, chavorí, churumbelito, chinorrillo, galopo, pimpollo, polluelo, pollito, angelote, cachorrillo, mozuco, mutil, umetxo, haur, nin, ninet, petitó, picariño, rapaciña, txikitín",
 5: "crío de teta, crío de pecho, rorrito, gamberrete, chabó, chaborrí, chavorrillo, guaguito, chiguito, plebe, cipotón, mocosuelo"
},
"se_abre_llave": {
 1: "puerta=puertas, coche, candado, caja fuerte, taquilla, buzón=buzon, cajón=cajon, armario, maleta, casa, cerradura, diario, cofre, portal",
 2: "puerta de casa, puerta del coche, maletero, garaje=puerta del garaje, trastero, cuarto, habitación, despacho, oficina, tienda, local, nave, almacén, bodega, sótano, desván, verja, cancela, portón, valla, reja, persiana metálica=persiana, cierre metálico, caja de caudales, caja de seguridad, joyero, baúl, arcón, archivador, mueble bar, vitrina, escritorio, secreter, cajonera, taquilla del gimnasio, taquilla del colegio, consigna, buzón de correos, apartado de correos, moto, bici=bicicleta, motocicleta, camión, furgoneta, caravana, autocaravana, barco, contador de la luz=contador, cuadro eléctrico, puerta blindada, cámara acorazada, caja de herramientas, maletín, botiquín, puerta trasera, esposas, grilletes, celda, calabozo, cárcel, hucha, alcancía, ventana, cerrojo, pestillo, piso, apartamento, chalé=chalet, iglesia, guantera, depósito de gasolina=tapón de la gasolina, ascensor, caja registradora, tractor, cofre del tesoro, mesilla, cómoda, cajón de la mesilla, tocador, aparador",
 3: "alhajero, armario eléctrico, puerta acorazada, mochila con candado, armero, vestuario, terraza, azotea, buhardilla, cobertizo, caseta, invernadero, caja de música, libro con candado, diario con candado, carpeta con candado, portafolios, maleta rígida, candado de bici, candado de maleta, cable antirrobo, antirrobo, cadena, bloqueo de volante, barra antirrobo, arranque del coche=contacto, lancha, yate, velero, avioneta, quad, puerta de jardín, portillo, barrera, máquina expendedora, máquina de tabaco, máquina recreativa, tragaperras, futbolín, parquímetro, arqueta, caja de contadores, armario de contadores, cuarto de contadores, rack=armario rack, caja fuerte de hotel, minibar, urna, cepillo de la iglesia, sagrario, relicario, cripta, panteón, mausoleo, castillo, mazmorra, faro, capilla, convento, ayuntamiento, colegio, aula, gimnasio, polideportivo, vestuarios, baño, aseo, cuarto de calderas, sala de máquinas, cuarto de basuras, cuadra, establo, corral, gallinero, granero, pajar, jaula, perrera, garaje comunitario, trastero comunitario, caja de fusibles, alarma, armario de medicinas, botiquín de casa, vitrina de trofeos, librería, biblioteca, cajita, estuche, cajetín de llaves=caja de llaves, cajón del escritorio, taquilla del trabajo, buzón del portal, habitación de hotel, archivo, bóveda, búnker, armería, vitrina de armas, armario de armas, polvorín, contenedor, contenedor marítimo, remolque, tráiler, vagón, furgón, cisterna, escotilla, trampilla, compuerta",
 4: "puerta de seguridad, puerta de emergencia, salida de emergencia, llave de paso, depósito de agua, aljibe, pozo, caseta del perro, caseta de herramientas, caseta de obra, depósito de gasoil, surtidor, cuadro de contadores, centro de transformación, caseta de la luz, armario de telecomunicaciones, armario de fibra, buzón de sugerencias, urna electoral, caja de donativos, cepillo de las ánimas, custodia, tabernáculo, registro, archivo histórico, caja de munición, cepo, cepo de la grúa, disco antirrobo, tuerca antirrobo, techo solar, cofre de techo, portabicis, portaesquís, baúl de moto, top case, maleta de moto, asiento de la moto, bloqueo de dirección, puerta del ascensor, cuarto de ascensores, lavandería, piscina comunitaria, pista de pádel, pista de tenis, finca, parcela, cortijo, masía, vestidor, armario empotrado, altillo, cajón secreto, compartimento secreto, puerta secreta, doble fondo, consigna de la estación, taquilla de la estación, bargueño, caja de puros, licorera, frigorífico con llave, nevera con llave, caja de costura, costurero",
 5: "quiosco=kiosco, puesto del mercado, caseta de feria, barraca, chiringuito, cámara frigorífica, congelador industrial, guardajoyas, relojero, caja de relojes, monedero, petaca, pitillera, taquilla de Amazon=Amazon Locker, taquilla inteligente, Citypaq, consigna automática, punto de recogida, candado Kensington, cabina del tren, cabina del maquinista, cabina del camión, cabina del avión, bodega del avión, camarote, campanario, torre del reloj, órgano, piano, vitrina de museo, urna de museo, escaparate, expositor, vitrina de joyería, mostrador, camerino, cabina de proyección, guardarropa, ropero, zapatero, baúl de viaje, boca de incendios, hidrante, tapa de alcantarilla, bolardo, pilona, cajero automático, datáfono, cancilla, esclusa, válvula, grifo de jardín, fuente pública, cajón del dinero"
},
"navidad_tipico": {
 1: "árbol de Navidad=árbol=arbol de navidad=arbol, belén=belen=nacimiento=pesebre, turrón=turron, regalos=regalo, Papá Noel=Papa Noel=Santa Claus=Santa, Reyes Magos=los Reyes=Reyes, lotería=loteria=lotería de Navidad=el Gordo, uvas=las uvas=doce uvas=campanadas, villancicos=villancico, polvorones=polvorón, roscón=roscón de Reyes, mazapán=mazapanes, cena de Nochebuena=Nochebuena, Nochevieja, luces=luces de Navidad, espumillón",
 2: "bolas=bolas de Navidad, estrella, guirnalda=guirnaldas, muérdago, calendario de adviento, zambomba, pandereta, cabalgata=cabalgata de Reyes, carbón=carbón dulce, carta a los Reyes=carta, carta a Papá Noel, caganer, tió=tió de Nadal=caga tió, Olentzero, cotillón, champán=cava, langostinos, gambas, cordero, cochinillo, pavo, besugo, sopa de marisco, consomé, mantecados, peladillas, bombones, fruta escarchada, panettone, turrón de Jijona, turrón de Alicante, turrón de chocolate, sidra, villancico de los peces en el río, campanas, campanilla, velas, corona de adviento, flor de pascua=poinsettia, acebo, renos=reno, Rudolph=Rudolf, trineo, duendes=elfos, Grinch=el Grinch, muñeco de nieve, calcetín=calcetines, chimenea, gorro de Papá Noel, jersey de Navidad=jersey feo, cena de empresa, comida de Navidad, cena familiar, amigo invisible, aguinaldo, cesta de Navidad, tarjetas de Navidad=postales=christmas, mercadillo de Navidad, pista de hielo, belén viviente, San Silvestre=carrera de San Silvestre, discurso del Rey, Mamá Chicho, Cortylandia, Solo en casa, Love Actually, Qué bello es vivir, Mariah Carey=All I Want for Christmas Is You, Last Christmas, Jingle Bells, Noche de paz, Campana sobre campana, El tamborilero, Ramón García=capa de Ramón García, Anne Igartiburu, Puerta del Sol=Sol, día de los Inocentes=Inocentes, Navidad, Nochebuena cena, Día de Navidad=25 de diciembre, Reyes día=6 de enero, niños de San Ildefonso=bombo, décimo, vacaciones de Navidad, misa del gallo, Jesús=niño Jesús, Virgen María=María, San José=José, buey y mula, pastores, ángel, estrella de Belén, portal de Belén, Melchor, Gaspar, Baltasar, camellos, paje real, oro incienso y mirra, uvas de la suerte, ropa interior roja=bragas rojas, brindis, matasuegras, confeti, purpurina, lazos, papel de regalo, envolver regalos, adornos, decoración navideña, iluminación, alumbrado de Vigo=luces de Vigo, Suchard=turrón Suchard, El Almendro=vuelve a casa por Navidad, anuncio de la lotería, anuncio de Freixenet, anuncio de El Almendro, chocolate caliente=chocolate con churros, churros, castañas asadas=castañas, castañero, anís=anís del Mono, botella de anís, cascanueces, Cuento de Navidad, Scrooge, Polar Express, belenes",
 3: "nieve artificial, abeto, pino, figuritas del belén, musgo, corcho, río de papel de plata=papel de plata, serrín, pastorcillo, ovejas, burro, Reyes de Oriente, carroza, caramelos=lanzamiento de caramelos, rosco con sorpresa, haba del roscón, chocolate a la taza, turrón de yema, turrón de coco, turrón de mazapán, turrón de Agramunt, guirlache, alfajores, hojaldrinas, rosquillas de vino, mantecados de Estepa, polvorones de Estepa, mazapán de Toledo, figuritas de mazapán, anguila de mazapán, pan de Cádiz, turrón de nata y nueces, turrón de praliné, El Almendro, bombones Nestlé caja roja=caja roja, galletas danesas=lata de galletas, caja azul de galletas, Baileys, cava Freixenet, Codorníu, sidra El Gaitero, El Gaitero, cordero asado, lechazo, pavo relleno, ostras, nécoras, centollo, percebes, cigalas, bogavante, angulas, gulas, foie=foie gras, canelones=canelones de San Esteban, escudella, sopa de galets, galets, carn d'olla, sopa de almendras, turrón de guirlache, arrope, buñuelos, pestiños, roscos de vino, huesillos, piñonate, mantecadas, mazapán de Soto, Felices Fiestas, Feliz Navidad=feliz navidad, Feliz Año=Feliz año nuevo, Próspero año nuevo, Merry Christmas, Ho ho ho, jo jo jo, Navidades, Felices Pascuas, Natividad, adviento, Epifanía, Día de Reyes, San Esteban, Inmaculada, puente de diciembre, Año Nuevo=día de Año Nuevo, víspera de Reyes, noche de Reyes, Santos Inocentes=inocentada=muñeco de papel, Concierto de Año Nuevo=Concierto de Viena, Marcha Radetzky, especial de Nochevieja, Martes y Trece, José Mota, Cachitos, Cachitos de hierro y cromo, Raphael, Cristina Pedroche=vestido de Pedroche, Chicote, castañuelas, Los peces en el río, Arre borriquito, Hacia Belén va una burra, Ya vienen los Reyes Magos, Dime niño de quién eres, La marimorena=Ande ande ande, Mi burrito sabanero, Feliz Navidad (José Feliciano), Fum fum fum, El pequeño tamborilero, Blanca Navidad=White Christmas, Rudolph the Red-Nosed Reindeer, Santa Claus Is Coming to Town, Let It Snow, Rockin' Around the Christmas Tree, Navidad Navidad dulce Navidad=Navidad Navidad, Rodolfo el reno, Santa Claus llegó a la ciudad, nieve, frío, marisco, cuñado=cuñados=el cuñado, jamón=jamón ibérico, canapés, croquetas, entremeses, embutidos, merluza, bacalao, lombarda, cardo, sopa de ajo, compota, rebajas, Ferrero Rocher, Lindt, Toblerone, Coca-Cola, anuncio de Coca-Cola, Elf, Klaus, Pesadilla antes de Navidad, Grinch película, Abel Caballero, lubina a la sal, pularda, capón, cochinillo asado, cabrito, carabineros, cóctel de gambas, salmón ahumado, ensaladilla, ostras, Delaviuda, Lacasa, Antiu Xixona, 1880, Doña Jimena, La Estepeña, Vicens, Pastelería Mallorca, Pascuas, Herodes, castillo de Herodes, lavandera, herrero, posada, puente del belén, pozo, palmeras, estrella fugaz, tira de luces, árbol de plástico, árbol natural, figurita del roscón, corona de cartón, roscón de nata, roscón de trufa, turrón blando, turrón duro, Wham, Ana Obregón, especial de Martes y Trece, cuesta de enero, rebajas de enero, ticket regalo, segundo premio, tercer premio, cuarto premio, quinto premio, participaciones, Casa de Correos, Kilómetro cero, carillón, campanadas de Canarias, una hora menos en Canarias, uvas peladas, uvas en lata, salir con el pie derecho, Ferrero, Mon Chéri, Moët, Juvé y Camps, Casa Mira, Cabalgata de Alcoy, Auto de los Reyes Magos, Vijanera, Jarramplas, Cascamorras, Endiablada, Mesa del Pino, coro, mercadillo, belén de Sol, belén monumental, belén de Arcos, zambombá de Arcos, Mari Domingi, gafas de año nuevo, pelucas, bica, roscón de Cádiz, mantecadas de Astorga, polvorones de Tordesillas, pan de higo, turrón de frutas, mazapán de Sobrinos de Mira, pavo trufado, cardo con almendras, lombarda con manzana, besugo a la madrileña, gambas al ajillo, langostinos de Sanlúcar, gamba roja, crema de marisco, sopa de pescado, salpicón, caviar, trufa negra, rabo de toro, pierna de cordero, cordero al horno, chuletillas, setas",
 4: "Mare de Déu, Sant Esteve, Nadal, Cap d'Any, Tió de Nadal, cagatió, pastorets, Els Pastorets, Cant de la Sibil·la=Canto de la Sibila, Fira de Santa Llúcia, Santa Llúcia, neules, barquillos, turrón de Xixona, braç de gitano, tronco de Navidad=tronco de chocolate=bûche de Noël, Christmas pudding, mince pie, stollen, lebkuchen, galletas de jengibre=hombre de jengibre=gingerbread, casa de jengibre, pan de jengibre, ponche, vino caliente=glühwein, eggnog, rompope, ponche de huevo, chocolate con turrón, Olentzero vasco, Apalpador, Anguleru, belén napolitano, belén de Murcia=belenes murcianos, Salzillo, belén de Salzillo, Ferias de Navidad de la Plaza Mayor=mercadillo de la Plaza Mayor, Plaza Mayor, cotillón de Nochevieja, serpentinas, deseos de año nuevo, propósitos de año nuevo, compras navideñas, Cortylandia de El Corte Inglés, El Corte Inglés, anuncio de El Corte Inglés, anuncio de Ikea, Lotería del Niño=El Niño, Sorteo del Niño, pedrea, reintegro, Doña Manolita, Bruja de Oro, La Bruja de Oro, salud que es lo importante, Reloj de la Puerta del Sol, cuartos=los cuartos, cava con anillo de oro=anillo de oro en la copa",
 5: "Casa Mira, Santa Teresa yemas, yemas de Santa Teresa, almendras garrapiñadas, garrapiñadas, castañas en almíbar, marrón glacé, frutas confitadas, higos secos, dátiles, nueces, avellanas, piñones, pasas, orejones, ciruelas pasas, turrón de Cádiz, tortell de Reis, Tortell, cochinillo de Segovia, cigalas cocidas, villancicos en la plaza, coro de villancicos, zambombada=zambombá, zambomba jerezana=zambombas de Jerez, ronda de aguinaldos, aguilando"
},
})
MANO.update({
"tiene_tapa": {
 1: "olla=ollas, cazuela, cacerola, sartén=sarten, botella, bote, caja, váter=vater=wáter=inodoro=retrete=taza del váter, tarro, frasco, libro=libros, táper=tupper=tupperware=tuper=taper, termo, cubo de basura=basura=papelera=cubo, piano, bolígrafo=boli=bolígrafos, rotulador, lata, cofre, baúl=baul",
 2: "cazo, arcón=arcon, ataúd=ataud=féretro, alcantarilla, pozo, ordenador portátil=portátil=portatil, móvil=movil=teléfono, mando=mando a distancia, lavadora, yogur=yogures=yogurt, bote de mermelada=tarro de mermelada, botella de agua, cantimplora, tetera, cafetera=cafetera italiana, jarra, olla exprés=olla express=olla a presión, freidora, Thermomix=thermomix, batidora de vaso, licuadora, tarro de cristal, bote de pastillas, pastillero, joyero, caja de música, caja de zapatos, caja de herramientas, caja de galletas=lata de galletas, tubo de pasta de dientes=pasta de dientes, crema=bote de crema, desodorante, pintalabios=barra de labios=pintalabio, rímel=rimel, colonia=perfume, pegamento=barra de pegamento, cola, típex=tipex, subrayador, pendrive=lápiz de memoria=memoria USB, cámara=cámara de fotos=objetivo, cuaderno=libreta, carpeta, agenda, estuche, funda de gafas=estuche de gafas, contenedor=contenedor de basura, depósito, cisterna, fiambrera, tartera, vaso térmico, vaso de café para llevar=vaso de café, azucarero, mantequillera, sopera, salero, puchero, sandwichera, hucha, nevera portátil=nevera de playa, móvil de tapa=teléfono de concha=móvil de concha, Pringles=bote de Pringles=lata de Pringles, Cola Cao=bote de Cola Cao, Nesquik, Nutella=bote de Nutella, bote de café, lata de pintura=bote de pintura, caja de bombones, champú=bote de champú, gel=bote de gel, ketchup=bote de ketchup, mayonesa, mostaza, biberón=biberon, hervidor=hervidor de agua, polvera, maquillaje compacto=polvos compactos, cacao=bálsamo labial=protector labial, tarro de miel, wok, cuaderno de tapas duras, caja de cartón, caja de regalo",
 3: "capó=capo=capó del coche, mechero zippo=zippo=mechero, reloj de bolsillo=reloj de tapa=saboneta, Nintendo DS=Nintendo 3DS=DS, lavadora de carga superior, congelador=congelador horizontal, arcón congelador, potito=tarro de comida de bebé, bote de leche en polvo, cesta de picnic, costurero=caja de costura, pupitre, canapé=cama canapé, caja de juguetes, lata de sardinas=lata de atún=lata de conserva=conserva, natillas, flan, tarrina=tarrina de helado=helado, tarrina de mantequilla, queso de untar=Philadelphia, pluma=pluma estilográfica, pintaúñas=esmalte de uñas, botiquín, caja de primeros auxilios, estuche de lentillas=caja de lentillas, estuche de los AirPods=AirPods=funda de auriculares=cascos inalámbricos, bidón, garrafa, barril, panera, quesera, cubo de fregar, cajetilla de tabaco=paquete de tabaco, pitillera, petaca, tabaquera, caja de puros, bote de aceitunas, frasco de perfume, bote de crema solar=crema solar, tubo de crema, paleta de sombras=sombra de ojos, colorete, vaselina, tayín=tajine, cuscusera, vaporera, cocotte=cocotera, olla de cocción lenta=slow cooker, gofrera, barbacoa, tostadora de sándwiches, arrocera, yogurtera, especiero, pimentero, bombonera, caja fuerte, urna, urna funeraria, sarcófago, arqueta, tapa de registro=registro, depósito de agua=aljibe, depósito de gasolina=depósito del coche, termo de café, tarro de galletas=galletero, caja de té, lata de té, bote de basura, pedal de basura=cubo de pedal, papelera con tapa, buzón de correos, cenicero, carcasa del móvil=funda del móvil, tapa de la batería, mando de la tele, calculadora, ordenador, torre del ordenador, consola, caja de CD=caja de un CD=CD, DVD=caja de DVD, videojuego, caja de pañuelos, toallitas=paquete de toallitas, bote de toallitas, botella de vino, tarro de cristal con tapa, tinaja, vasija, cántaro, cubo de pintura, piscina=cubierta de la piscina, jacuzzi, bañera de hidromasaje, pozo de agua, alcantarilla de la calle, boca de incendios",
 4: "zapato de tacón=tacón=tacones=tapa del tacón, enchufe=tapa del enchufe, cuadro eléctrico=caja de fusibles, secreter=buró=escritorio de tapa, banco con arcón=banco baúl, puf baúl=puf con almacenaje, sombrerera, compostador, tonel, Biblia, diccionario, enciclopedia, libro de tapa dura, libro de tapa blanda, cómic=tebeo, álbum de fotos, álbum de cromos, carpeta de anillas, archivador, portafolios, cartapacio, chupete=capuchón del chupete, bote de pegamento, bote de témperas=témpera, caja de acuarelas=acuarelas, caja de lápices de colores, plumier, caja de ceras, termo de sopa, olla de barro, olla de cobre, marmita, perol, caldero, cazuela de barro, paellera con tapa, quesera de cristal, sopera de porcelana, tetera china, samovar, chocolatera, lechera, azucarero de porcelana, jarra de cerveza=jarra con tapa=jarra bávara, cubitera, coctelera, bote de cocina, bote de especias, molinillo de pimienta, robot de cocina, olla programable, horno holandés, nevera de camping=cooler, termo de camping, bidón de agua, cuba, depósito de gasoil, cisterna de camión, contenedor de reciclaje, contenedor amarillo, contenedor azul, contenedor verde, contenedor marrón, contenedor de vidrio, contenedor de pilas, papelera de reciclaje, iglú de vidrio, alcorque, sumidero, tapa de alcantarilla, imbornal, boca de riego, pozo negro, fosa séptica, tumba=lápida, osario, relicario, píxide, copón, incensario, cofre del tesoro, arqueta de madera, caja de caudales, caja registradora, buzón de casa, caja de música con bailarina, guardajoyas, polvera antigua, perfumero, frasco de sales, bote de bastoncillos, caja de tiritas, bote de vitaminas, bote de jarabe=jarabe, frasco de medicina, inhalador, colirio, estuche del termómetro, estuche de gafas de sol, estuche de joyas, estuche de reloj, estuche de violín=funda de violín, estuche de guitarra=funda de guitarra, estuche de trompeta, clavecín=clave, armonio, caja de herramientas metálica, caja de pesca, caja de cebos, caja de aparejos, nevera de pesca, botiquín de viaje, maleta rígida, cofre de techo=cofre de coche, maletero de moto=baúl de moto=top case, alforjas, depósito de la moto, tapa de la gasolina, tapa del radiador, tapa del aceite, depósito del limpiaparabrisas, batería del coche",
 5: "cántara, botijo, lebrillo, olla ferroviaria, puchero de barro, quesera de mármol, mantequera, salsera, compotera, frutero con tapa, caramelera, galletera de lata, caja de lata, bote de Nocilla=Nocilla, bote de Colacao=Colacao, Danone, Petit Suisse, Danonino, Actimel, caja de Ferrero Rocher=Ferrero Rocher, Mon Chéri, caja de Lacasitos=Lacasitos, Tic Tac=caja de Tic Tac, Smints, caja de chicles, Pez=dispensador Pez, Kinder sorpresa=huevo Kinder, Kinder Joy, Game Boy Advance SP, Nintendo 3DS XL, MacBook, Chromebook, ordenador antiguo, máquina de escribir=funda de la máquina de escribir, tocadiscos, radiocasete=pletina, reproductor de CD=discman, walkman, cámara analógica, caja de diapositivas, proyector, prismáticos, telescopio, objetivo de cámara, webcam=tapa de la webcam, ratón inalámbrico, mando de consola, mando de la Wii, termo eléctrico, caldera, contador de agua, contador de luz, caja de registro, caja de empalmes, enchufe de exterior, linterna, reloj de pulsera=reloj con tapa, caja de reloj, saboneta de oro, guardapelo=medallón, relicario de cuello, colgante con foto, anillo con tapa=anillo veneno, polvera de plata, perfumero antiguo, pastillero de plata, caja de rapé, tabaquera de plata, mechero de gasolina, encendedor, pitillera de plata, petaca de whisky, botella de licor, decantador, licorera, frasca, damajuana, garrafón, bidón de leche, cántara de leche, lechera de aluminio, olla de lentejas, fiambrera de aluminio, tartera metálica, bocadillera, portabocadillos, sandwichera de plástico, porta tortillas, vuelve tortillas=vuelvetortillas=tapa de la tortilla, quesera de corcho, hielera, termo de hielo, termo de leche, porta biberones, esterilizador de biberones, calientabiberones, potito de fruta, tarrito, bote de papilla, orinal=bacinilla, silla con orinal, caja de pañales, cubo de pañales, contenedor de pañales, cubo de compost, vermicompostador, depósito de lluvia, aljibe de lluvia, pozo de registro, pozo artesiano, aljibe árabe, tapa de la cisterna, bote sifónico, sumidero de ducha, desagüe, rejilla, sumidero de terraza"
},
"cancion_shakira": {
 1: "Hips Don't Lie=Hips Dont Lie, Waka Waka=Waka Waka Esto es África=Waka Waka This Time for Africa=Waka waka eh eh, Loca, La tortura, Whenever Wherever=Whenever, Ojos así=Ojos asi, Estoy aquí=Estoy aqui, Antología=Antologia, Pies descalzos sueños blancos=Pies descalzos, Bzrp Music Sessions Vol. 53=Music Sessions 53=Session 53=Sesión 53=Bzrp 53=Bzrp=Shakira Bizarrap=Bizarrap=Sesión de Bizarrap=Music Session 53, Te felicito, Chantaje, La bicicleta, She Wolf=Loba, Suerte, Rabiosa, TQG, Can't Remember to Forget You=Cant Remember to Forget You, Monotonía=Monotonia, Clandestino",
 2: "Underneath Your Clothes, Inevitable, Dónde están los ladrones=Donde estan los ladrones, Ciega sordomuda=Ciega sorda muda, Moscas en la casa, Si te vas, Tú=Tu, No creo, Octavo día=Octavo dia, Que me quedes tú=Que me quedes tu, Objection=Objection Tango, Te dejo Madrid, Las de la intuición=Las de la intuicion, Don't Bother=Dont Bother, Illegal, Hay amores, Gitana=Gypsy, Sale el sol, Antes de las seis, Addicted to You, Empire, Dare=Dare La La La=La La La=La La La Brazil 2014, Me enamoré=Me enamore, Perro fiel, Trap, Nada, Comme moi, Puntería=Punteria, Soltera, El Jefe, Acróstico=Acrostico, Copa vacía=Copa vacia, Día de enero=Dia de enero, Lo hecho está hecho=Lo hecho esta hecho, Gordita, Did It Again, Give It Up to Me, Beautiful Liar, Try Everything, Me gusta, Girl Like Me, Don't Wait Up=Dont Wait Up, Entre paréntesis=Entre parentesis, Un poco de amor, Dónde estás corazón=Donde estas corazon, Pienso en ti, No=No Shakira, Nunca me acuerdo de olvidarte, Zoo, Última=Ultima, Cohete, Nassau, Tiempo sin verte, Rules, Ready for the Good Times, Te aviso te anuncio=Te aviso te anuncio Tango, Años luz=Años luz Shakira, Mariposas, Tu boca, Devoción=Devocion, Lo que más=Lo que mas, Islands, Amarillo, Toneladas, Medicine, Mon amour",
 3: "Quiero, Vuelve, Se quiere se mata, Te necesito, Te espero sin remedio, Que vuelvas, Sombra de ti, Eyes Like Yours, The One, Fool, Poem to a Horse, Rules, En diciembre, Escondite inglés=Escondite ingles, Lo imprescindible, Obtener un sí=Obtener un si, La pared, Your Embrace, How Do You Do, Animal City, Hey You, Costume Makes the Clown, Something, Timor, Dreams for Plans, Long Time, Why Wait, Spy, Men in This Town, Good Stuff, Lo que más, Waka Waka Esto es África, Spotlight, Cut Me Deep, 23=Twenty Three, The One Thing, Broken Record, You Don't Care About Me=Nunca me acuerdo, Coconut Tree, Deja vu=Déjà vu, When a Woman, What We Said, Comme moi, Puntería con Cardi B, Pienso en ti, Inevitable acústica, Octavo día, Donde están los ladrones, Moscas en la casa, Estoy aquí, Antología, Te espero sin remedio, Un poco de amor, Pies descalzos, Ojos así",
 4: "Magia, Esta noche voy contigo, Tus gafas oscuras=Gafas oscuras, Peligro, Brujería=Brujeria, Peligro=Peligro Shakira, Loca con El Cata=Loca El Cata, Gordita con Residente=Residente, Rabiosa con Pitbull=Rabiosa Pitbull, Chantaje con Maluma, Clandestino con Maluma, Trap con Maluma, Me enamoré, La bicicleta con Carlos Vives, Te felicito con Rauw Alejandro, Monotonía con Ozuna, Copa vacía con Manuel Turizo, El Jefe con Fuerza Regida, Puntería con Cardi B, Entre paréntesis con Grupo Frontera, Cohete con Rauw Alejandro, Soltera, Nassau, Última",
 5: "Lo imprescindible, Hips Don't Lie con Wyclef Jean, Beautiful Liar con Beyoncé, Can't Remember to Forget You con Rihanna, Medicine con Blake Shelton, La La La con Carlinhos Brown, Dare, Underneath Your Clothes, Hay amores, Inevitable, Antes de las seis, Me gusta con Anuel AA, Girl Like Me con Black Eyed Peas, Try Everything de Zootrópolis=Zootrópolis, Zoo de Zootrópolis 2, Puntería, Bzrp 53 con Bizarrap, Acróstico para Milan y Sasha, Copa vacía, Nassau, Soltera, Tiempo sin verte"
},
"personaje_dc": {
 1: "Batman=Bruce Wayne, Superman=Clark Kent=Kal-El, Wonder Woman=Mujer Maravilla=Diana Prince, Joker=el Joker=Guasón=el Guasón, Flash=Barry Allen, Aquaman=Arthur Curry, Robin, Catwoman=Gatúbela=Selina Kyle, Harley Quinn=Harley, Green Lantern=Linterna Verde=Hal Jordan, Lex Luthor=Luthor, Supergirl=Kara Zor-El, Cyborg, Batgirl, Pingüino=el Pingüino=Penguin=Oswald Cobblepot",
 2: "Bane, Acertijo=el Acertijo=Riddler=Enigma=Edward Nygma, Dos Caras=Two-Face=Harvey Dent, Hiedra Venenosa=Poison Ivy=Pamela Isley, Espantapájaros=Scarecrow=Jonathan Crane, Mr. Freeze=Señor Frío=Victor Fries, Shazam=Capitán Marvel=Billy Batson, Green Arrow=Flecha Verde=Oliver Queen, Detective Marciano=Martian Manhunter=J'onn J'onzz, Darkseid, Brainiac, General Zod=Zod, Doomsday, Lois Lane, Alfred=Alfred Pennyworth, Comisario Gordon=Jim Gordon=Gordon=James Gordon=Comisionado Gordon, Nightwing=Ala Nocturna=Dick Grayson, Deathstroke=Slade Wilson, Black Adam, Constantine=John Constantine, La Cosa del Pantano=Swamp Thing, Raven=Cuervo, Starfire, Chico Bestia=Beast Boy, Hawkman=Halcón, Hawkgirl, Black Canary=Canario Negro, Zatanna, Deadshot, Killer Croc, Sinestro, Flash Reverso=Reverse-Flash=Zoom, Steppenwolf, Bizarro, Peacemaker=El Pacificador, Blue Beetle=Escarabajo Azul, Jimmy Olsen, Perry White, Krypto, Jason Todd=Red Hood=Capucha Roja, Damian Wayne, Ra's al Ghul=Ras al Ghul, Talia al Ghul, Lobo, Sandman=Morfeo=Sueño, Rorschach, Doctor Manhattan=Dr. Manhattan, Ozymandias, Amanda Waller, Kid Flash=Wally West, Superboy, Batwoman, Mera, Atom=Átomo, Firestorm, Hombre Plástico=Plastic Man, Booster Gold, Capitán Frío=Captain Cold, Gorila Grodd=Grodd, Cheetah, Ares, Mister Mxyzptlk=Mxyzptlk, Power Girl, Huntress=Cazadora, Oráculo=Oracle, Tim Drake=Red Robin, Sombrerero Loco=Mad Hatter, Clayface, Man-Bat, Máscara Negra=Black Mask, Lucius Fox, King Shark=Tiburón Rey, Capitán Bumerán=Captain Boomerang, Rick Flag, Katana, El Diablo, Encantadora=Enchantress, Static Shock=Static, Lucifer=Lucifer Morningstar, V=V de Vendetta, Jor-El, Steve Trevor",
 3: "Hipólita=Hippolyta, Donna Troy=Wonder Girl, Iris West, Cisco Ramon=Vibe, Caitlin Snow=Killer Frost, Capitán Átomo, Black Manta=Manta Negra, Ocean Master=Orm, Vandal Savage, Jay Garrick, Alan Scott, Stargirl, Doctor Fate=Kent Nelson, Solomon Grundy, Metallo, Parásito=Parasite, Toyman, Livewire, Faora, Brainiac 5, Cyborg Superman, Silver Banshee, Mongul, Mister Miracle, Big Barda, Orión=Orion, Metron, Granny Goodness, Desaad, Kalibak, Etrigan, Deadman, Ragman, Espectro=Spectre, Muerte=Death, Hush, Firefly, Ventrílocuo=Ventriloquist=Scarface, Calendar Man, Victor Zsasz=Zsasz, Hugo Strange, Profesor Pyg, Kilowog, Guy Gardner, John Stewart, Kyle Rayner, Jessica Cruz, Simon Baz, Atrocitus, Larfleeze, Parallax, Nekron, Despero, Starro, Amazo, Doctor Light, Terra, Jericho, Trigon, Hermano Sangre=Brother Blood, Robotman, Elasti-Girl, Crazy Jane, Cassie Sandsmark, Circe, Giganta, Doctor Poison, Maxwell Lord, Mirror Master=Maestro de los Espejos, Heat Wave=Ola de Calor, Weather Wizard, Trickster=Embaucador, Savitar, Vulko, Jonathan Kent=Pa Kent, Martha Kent, Lana Lang, Lucy Lane, Etta Candy, Thomas Wayne, Martha Wayne, Joe Chill, Carmine Falcone=Falcone, Harvey Bullock=Bullock, Renee Montoya, Vicki Vale, Stephanie Brown=Spoiler, Cassandra Cain, Barbara Gordon, Azrael, Anarky, KGBeast, Ace=Ace el Bati-sabueso, Bat-Mite, Búho Nocturno=Nite Owl, Espectro de Seda=Silk Spectre, Comediante=El Comediante, Jonah Hex, Sargento Rock, Kamandi, The Question=La Pregunta, Vigilante, Polka-Dot Man, Bloodsport, Ratcatcher, Mary Marvel, Doctor Sivana, Mister Mind, Mister Terrific, Wildcat, Hourman, Johnny Thunder, Rip Hunter, Jaime Reyes, Ted Kord, Conner Kent, Jon Kent, Superman Prime, Bart Allen=Impulso, Jessie Quick, Max Mercury",
 4: "Doctor Mid-Nite, Atom Smasher, Black Lightning=Rayo Negro, Thunder, Lightning, Katana, Halcón y Paloma=Hawk and Dove, Paloma=Dove, Creeper, Animal Man, Phantom Stranger=Extraño fantasma, Madame Xanadu, Zatara, Sargon, Doctor Occult, Mister Nobody, Negative Man=Hombre Negativo, Flex Mentallo, Danny the Street, The Chief=El Jefe, Monsieur Mallah, The Brain=El Cerebro, Madame Rouge, General Immortus, Ravager=Rose Wilson, Bombshell, Kid Devil, Aqualad=Garth, Tempest, Arsenal=Roy Harper=Speedy, Cyborg Superman=Hank Henshaw, Kryptonite Man, Ultraman, Owlman, Superwoman, Power Ring, Johnny Quick, Non, Ursa, Atlas, Prometheus, Black Hand=Mano Negra, Black Racer, Highfather, Lightray, Forager, Kanto, Glorious Godfrey, Mantis, Killer Moth, Mr. Zsasz, Lady Shiva, David Cain, Bronze Tiger, Richard Dragon, Doctor Psycho, Silver Swan, Minotauro, Phobos, Deimos, Hades, Zeus, Poseidón, Hermes, Artemis, Nubia, Philippus, Queen Atlanna=Atlanna, Tula, Dolphin, Aquagirl, Fire, Ice, Guy Gardner, Booster Gold, Skeets, Beetle, Elongated Man=Hombre Elástico=Ralph Dibny, Sue Dibny, Red Tornado=Tornado Rojo, Metamorpho, Black Orchid, Captain Comet, Adam Strange, Space Ranger, Tomahawk, Enemy Ace, Unknown Soldier=Soldado Desconocido, Blackhawk, Sgt. Rock, Abby Arcane, Anton Arcane, Matt Cable, Chas Chandler, Papa Midnite, Nergal, Mazikeen, Deseo, Desesperación, Delirio, Destrucción, Destino, Corintio, Lucien, Matthew el cuervo, Calliope, Rose Walker, Unity Kinkaid, Hob Gadling",
 5: "Wesley Dodds, Ted Knight, Jack Knight, Starman, Shade, Mist, Doctor Phosphorus, Arnold Wesker, Basil Karlo, Matt Hagen, Waylon Jones, Garfield Lynns, Kirk Langstrom, Roman Sionis, Jervis Tetch, Victor Fries, Nora Fries, Lew Moxon, Rupert Thorne, Black Spider, Cluemaster, Ten-Eyed Man, Kite Man, Condiment King, Crazy Quilt, Tweedledum, Tweedledee, Mr. Zsasz, Deacon Blackfire, Maxie Zeus, Great White Shark, Professor Milo, Doctor Death, Signalman, Blockbuster, Copperhead, Electrocutioner, KGBeast, Lock-Up, Magpie, Mister Toad, Orca, Ratcatcher, Spellbinder, Tally Man, Zebra-Man, Abattoir, Joe Chill, Owlman, Talon, Court of Owls=Corte de los Búhos, Lincoln March, Mr. Bloom, Gotham Girl, Duke Thomas, The Signal, Bluebird, Orphan, Batwing, Batman Beyond=Terry McGinnis, Ace the Bat-Hound, Streaky, Comet the Super-Horse, Beppo the Super-Monkey, Bat-Cow, Titus, Jarro, Mister Mxyzptlk, Bat-Mite, Ambush Bug, Detective Chimp, Gorilla Grodd, Monsieur Mallah, Sam Simeon, Congorilla, Rex the Wonder Dog, Captain Carrot, Hoppy the Marvel Bunny, Tawky Tawny, Uncle Marvel, Freddy Freeman, Mister Atom"
},
"coctel": {
 1: "mojito, margarita, piña colada=pina colada, daiquiri=daikiri, sangría=sangria, cosmopolitan=cosmo, caipiriña=caipirinha=caipiriña de lima, gin tonic=gin-tonic=gintonic, cuba libre=cubata=ron cola=ron con cola, tequila sunrise, sex on the beach, martini=dry martini=martini seco, bloody mary, spritz=aperol spritz=aperol, tinto de verano, kalimotxo=calimocho, negroni, mai tai",
 2: "long island=long island iced tea, manhattan, old fashioned, whisky sour=whiskey sour, pisco sour, caipiroska, destornillador=screwdriver=vodka con naranja, blue lagoon=laguna azul, mimosa, bellini, moscow mule, gimlet, tom collins, john collins, sidecar, ruso blanco=white russian, ruso negro=black russian, espresso martini, paloma, zombie=zombi, singapore sling, kir, kir royal, agua de Valencia, carajillo, sangría de cava, rebujito, mojito de fresa, margarita de fresa, daiquiri de fresa, b-52=b52, mint julep, hurricane, americano, boulevardier, french 75, hugo=hugo spritz, tequila boom=tequila slammer=tequila boom boom=submarino, michelada, alexander=brandy alexander, grasshopper, kamikaze, leche de pantera, queimada, café irlandés=irish coffee, gin fizz, sazerac, cosmopolitan de fresa, pornstar martini=passion star martini, dirty martini, vesper, appletini=apple martini, lemon drop, cóctel de champán=champagne cocktail, ponche, sangría blanca, piña colada sin alcohol, mojito sin alcohol, San Francisco, Shirley Temple, Virgin Mary, Rossini, Tintoretto, Garibaldi, Godfather=Padrino, Rob Roy, Rusty Nail, Harvey Wallbanger, Sea Breeze, Woo Woo, Fuzzy Navel, Greyhound, Salty Dog, Cape Codder, Bay Breeze, Clover Club, Pink Lady, Aviation, Bramble, Penicillin, Paper Plane, Last Word, Dark and Stormy=Dark 'n' Stormy, Painkiller, Bahama Mama, Blue Hawaiian, Planter's Punch=Planters Punch, Rum Punch, Hemingway=Hemingway Daiquiri=Papa Doble",
 3: "Ramos Gin Fizz, Corpse Reviver, Mary Pickford, El Presidente, Canchánchara=Canchanchara, Batida, Caipiríssima=Caipirissima, Rabo de Galo, Chilcano, Pisco Punch, Pisco tonic, Chuflay, Terremoto, Cola de mono, Fernet con coca=fernet con Coca-Cola=fernet, Clericó, Godmother, Stinger, Bronx, Hanky Panky, Martinez, Gibson, French Martini, Madras, Bloody Caesar=Caesar, Chelada, clara=shandy=panaché, Sangrita, Bloody Maria, El Diablo, Tequila Sunset, Matador, Batanga, Mezcal Mule, Oaxaca Old Fashioned, Cantarito, Charro Negro, Tommy's Margarita=Tommys Margarita, Frozen Margarita=margarita frozen, café asiático=asiático, barraquito, eggnog=ponche de huevo, Hot Toddy=toddy, grog, vino caliente=glühwein=vino especiado=mulled wine, zurracapote, Bacardi=Bacardi cocktail=cóctel Bacardí, Scorpion, Navy Grog, Jungle Bird, Fog Cutter, Missionary's Downfall, Suffering Bastard, Three Dots and a Dash, Test Pilot, Saturn, Negroni Sbagliato=Sbagliato, Milano-Torino=Milano Torino, Puccini, Buck's Fizz, Black Velvet, Death in the Afternoon=muerte en la tarde, Campari spritz, limoncello spritz, Spritz Veneziano, Mojito cubano, Mojito royal, Caipirinha de maracuyá, Mai Tai de Trader Vic, Blue Margarita, Margarita de mango, Agua de Sevilla, Ponche de frutas, Sangría de frutas, Tinto con limón, Rebujito sevillano, Café carajillo=carajillo de ron=carajillo de coñac, Belmonte, Gin tonic de pepino",
 4: "Vieux Carré, Bijou, Tuxedo, Brooklyn, Red Hook, Remember the Maine, Blood and Sand, Bobby Burns, Affinity, Monkey Gland, Hemingway Special, Floridita, Mulata, Mojito criollo, Daiquiri Floridita, Jack Rose, Ward Eight, Bee's Knees=Bees Knees, Southside, Gin Rickey=Rickey, French Connection, Fallen Angel, Between the Sheets, Corpse Reviver No. 2, White Lady=Dama Blanca, Clover Leaf, Army and Navy, Ramos Fizz, Silver Fizz, Golden Fizz, Royal Fizz, Sloe Gin Fizz, Singapore Gin Sling, Pegu Club, Hanky-Panky, Jasmine, Gold Rush, Brown Derby, Old Cuban, Gin Basil Smash, Trinidad Sour, Naked and Famous, Oaxaca Old-Fashioned, Division Bell, Industry Sour, Porn Star Martini, Breakfast Martini, Dirty Shirley, Aperol Sour, Amaretto Sour, Midori Sour, Orgasm, Screaming Orgasm, Slippery Nipple, Lemon Drop Martini, Chocolate Martini, Mudslide, Kahlúa con leche=kahlua con leche, Alabama Slammer, Tequila Mockingbird, Mojito de maracuyá, Caipirinha de fresa, Margarita de sandía, Paloma de pomelo, Ranch Water, Mezcalita, Tepache, Tequila con sangrita",
 5: "Pousse-café, Angel's Tip, Brandy Crusta, Sherry Cobbler=cobbler, Bamboo, Adonis, Rebujito de manzanilla, Tuxedo No. 2, Vieux Carre, Ramos, Morning Glory Fizz, Tom and Jerry, Blue Blazer, Whiskey Smash, Prescription Julep, Japanese Cocktail, Improved Whiskey Cocktail, Champs-Élysées, Widow's Kiss, Alaska, Bronx Cocktail, Satan's Whiskers, Corn 'n' Oil=Corn and Oil, Queen's Park Swizzle, Rum Swizzle, Ti' Punch, Ponche de leche, Cobra's Fang, Pearl Diver, Port Light, Royal Hawaiian, Nuclear Daiquiri, Daiquiri No. 4, Rum Old Fashioned, Canelazo, Chicha morada con pisco, Algarrobina, Capitán, Chilcano de pisco, Machu Picchu"
},
"ciudad_cataluna": {
 1: "Barcelona, Girona=Gerona, Tarragona, Lleida=Lérida, Sabadell, Terrassa=Tarrasa, L'Hospitalet de Llobregat=Hospitalet=L'Hospitalet=Hospitalet de Llobregat, Badalona, Reus, Mataró=Mataro, Sitges, Salou, Lloret de Mar=Lloret, Figueres=Figueras, Manresa, Vic=Vich, Cadaqués=Cadaques, Santa Coloma de Gramenet=Santa Coloma, Granollers, Tortosa",
 2: "Cornellà de Llobregat=Cornellà=Cornella=Cornellá, Sant Cugat del Vallès=Sant Cugat=San Cugat, Castelldefels, El Prat de Llobregat=El Prat=Prat de Llobregat=Prat, Rubí=Rubi, Viladecans, Mollet del Vallès=Mollet, Gavà=Gava=Gavá, Esplugues de Llobregat=Esplugues, Sant Boi de Llobregat=Sant Boi=San Baudilio, Cerdanyola del Vallès=Cerdanyola, Igualada, Vilanova i la Geltrú=Vilanova=Villanueva y Geltrú, Vilafranca del Penedès=Vilafranca=Villafranca del Panadés, Blanes, Olot, Calella, Cambrils, Tossa de Mar=Tossa, Palafrugell, Castell-Platja d'Aro=Platja d'Aro=Playa de Aro, Roses=Rosas, Begur=Bagur, L'Escala=La Escala, Puigcerdà=Puigcerda=Puigcerdá, La Seu d'Urgell=Seu d'Urgell=Seo de Urgel, Vielha=Viella=Vielha e Mijaran, Banyoles=Bañolas, Ripoll, Berga, Solsona, Cardona, Valls, El Vendrell=Vendrell, Calafell, Torredembarra, Amposta, Deltebre, La Ràpita=Sant Carles de la Ràpita=San Carlos de la Rápita, L'Ametlla de Mar=Ametlla de Mar, Mont-roig del Camp=Montroig, Montblanc, Falset, Balaguer, Tàrrega=Tarrega=Tárrega, Mollerussa, Cervera, Tremp, Sort, Ripollet, Montcada i Reixac=Montcada, Sant Adrià de Besòs=Sant Adrià=San Adrián de Besós, Martorell, Molins de Rei, Sant Feliu de Llobregat, Sant Joan Despí, Sant Just Desvern, El Masnou=Masnou, Premià de Mar, Vilassar de Mar, Arenys de Mar, Canet de Mar, Pineda de Mar, Malgrat de Mar, Santa Susanna, Sant Feliu de Guíxols=Sant Feliu de Guixols=San Feliu de Guixols, Calonge, Torroella de Montgrí=Torroella, Pals, Besalú=Besalu, Camprodon, Salt, Vila-seca=Vilaseca, Sant Sadurní d'Anoia=Sant Sadurní=San Sadurní de Noya, Castellar del Vallès, Barberà del Vallès, Sant Quirze del Vallès, Cardedeu, La Garriga, Caldes de Montbui, Sant Celoni, Llançà=Llança, Portbou, La Jonquera=La Junquera, Llívia=Llivia, Castelló d'Empúries=Castelló de Ampurias, Sant Pere Pescador, Manlleu, Torelló, Altafulla, Cubelles, Cunit, Sant Pere de Ribes, Badia del Vallès, Esparreguera, Olesa de Montserrat, Sant Vicenç dels Horts, Sant Andreu de la Barca, Abrera, Alcanar, Ulldecona, Móra d'Ebre, Gandesa, L'Hospitalet de l'Infant=Vandellòs i l'Hospitalet de l'Infant, Cassà de la Selva, Llagostera, Caldes de Malavella, Santa Coloma de Farners, Hostalric, Tordera, Arenys de Munt, El Port de la Selva, Empuriabrava",
 3: "Santa Cristina d'Aro, Palamós=Palamos, Sant Antoni de Calonge, L'Estartit=Estartit, Peratallada, Ullastret, La Bisbal d'Empordà=La Bisbal, Cruïlles, Monells, Corçà, Púbol, Verges, Bellcaire d'Empordà, Sant Joan de les Abadesses, Sant Joan les Fonts, Castellfollit de la Roca, Santa Pau, Rupit=Rupit i Pruit, Tavertet, L'Esquirol, Roda de Ter, Tona, Centelles, Seva, Viladrau, Montseny, Arbúcies, Breda, Sant Hilari Sacalm, Anglès, Amer, Bescanó, Sarrià de Ter, Vidreres, Maçanet de la Selva, Sils, Riudarenes, Fornells de la Selva, Celrà, Moià, Castellterçol, Navarcles, Sant Fruitós de Bages, Santpedor, Sallent, Súria, Navàs, Gironella, Puig-reig, Bagà, Guardiola de Berguedà, La Pobla de Lillet, Castellar de n'Hug, Gósol, Calaf, Capellades, Piera, Masquefa, Subirats, Gelida, Corbera de Llobregat, Vallirana, Begues, Cervelló, Pallejà, Castellbisbal, Montornès del Vallès, Les Franqueses del Vallès, La Roca del Vallès, L'Ametlla del Vallès, Palafolls, Sant Andreu de Llavaneres, Caldes d'Estrac, Sant Vicenç de Montalt, Argentona, Cabrils, Cabrera de Mar, Vilassar de Dalt, Premià de Dalt, Teià, Alella, Tiana, Montgat, Sant Fost de Campsentelles, Martorelles, Santa Perpètua de Mogoda, Polinyà, Sentmenat, Palau-solità i Plegamans, Lliçà d'Amunt, Parets del Vallès, Canovelles, Sant Pere de Torelló, Prats de Lluçanès, Constantí, La Pineda, Riudoms, Les Borges del Camp, L'Arboç, Segur de Calafell, Coma-ruga, Creixell, Roda de Berà, La Selva del Camp, Alcover, L'Espluga de Francolí, Vimbodí i Poblet=Poblet, Santes Creus, Prades, Cornudella de Montsant, Siurana, Miravet, Horta de Sant Joan, Ascó, Flix, Riba-roja d'Ebre, Batea, Corbera d'Ebre, L'Aldea, Camarles, Sant Jaume d'Enveja, La Sénia, Roquetes, Santa Bàrbara, Agramunt, Guissona, Les Borges Blanques, Alcarràs, Almacelles, Alpicat, Artesa de Segre, Ponts, Oliana, Organyà, El Pont de Suert, La Pobla de Segur, Esterri d'Àneu, Rialp, Llavorsí, Vall de Boí=La Vall de Boí=Taüll, Bellpuig, Juneda, Bossòst, Naut Aran=Baqueira=Salardú, Bellver de Cerdanya, Alp, La Molina, Queralbs, Ribes de Freser",
 4: "Vilanova del Camí, Òdena, Santa Margarida de Montbui, La Pobla de Claramunt, Vallbona d'Anoia, Sant Llorenç d'Hortons, Torrelavit, Sant Quintí de Mediona, Pacs del Penedès, Avinyonet del Penedès, Olèrdola, Castellet i la Gornal, Santa Margarida i els Monjos, Canyelles, Olivella, Collbató, El Bruc, Marganell, Castellbell i el Vilar, Sant Vicenç de Castellet, Rajadell, Aguilar de Segarra, Sant Martí Sesgueioles, Els Prats de Rei, Copons, Jorba, Calders, Monistrol de Calders, L'Estany, Collsuspina, Sant Quirze Safaja, Balsareny, Avià, Casserres, Saldes, Vallcebre, Cercs, Borredà, Montmajor, Capolat, Sant Julià de Llor i Bonmatí, La Cellera de Ter, Osor, Riells i Viabrea, Brunyola, Sant Gregori, Quart, Aiguaviva, Vilablareix, Bordils, Flaçà, Sant Jordi Desvalls, Madremanya, Sant Martí Vell, La Pera, Viladamat, Ventalló, L'Armentera, Vilajuïga, Pau, Palau-saverdera, Selva de Mar, Garriguella, Vilamaniscle, Rabós, Espolla, Capmany, Agullana, Darnius, Maçanet de Cabrenys, Peralada, Vilabertran, Vila-sacra, Fortià, Riumors, Bàscara, Sant Miquel de Fluvià, Torroella de Fluvià, Vilamacolum, Sant Mori, Vilopriu, Colomers, Jafre, Albons, La Tallada d'Empordà, Foixà, Rupià, Parlavà, Ultramort, Serra de Daró, Gualta, Fontanilles, Palau-sator, Mont-ras, Regencós, Vall-llobrega, Forallac, Sant Climent Sescebes, Cantallops, Masarac, Mollet de Peralada, Llers, Vilafant, Avinyonet de Puigventós, Cabanes, Lladó, Cistella, Navata, Sant Llorenç de la Muga, Albanyà, Terrades, Boadella i les Escaules, Les Planes d'Hostoles, Sant Feliu de Pallerols, Mieres, Tortellà, Argelaguer, Montagut i Oix, Beuda, Maià de Montcal, Sant Ferriol, Crespià, Esponellà, Vilademuls, Porqueres, Camós, Fontcoberta, Cornellà del Terri, Palol de Revardit, Sant Andreu Salou",
 5: "Vilanova de Prades, Ulldemolins, La Morera de Montsant, Porrera, Gratallops, Torroja del Priorat, Poboleda, Bellmunt del Priorat, El Lloar, La Vilella Alta, La Vilella Baixa, Capçanes, Marçà, El Masroig, Els Guiamets, Pradell de la Teixeta, Duesaigües, L'Argentera, Riudecanyes, Botarell, Vinyols i els Arcs, Riudecols, Alforja, L'Aleixar, Maspujols, Castellvell del Camp, Almoster, Vilaplana, La Riba, Mont-ral, Capafonts, La Febró, Vallclara, Vilaverd, Rocafort de Queralt, Sarral, Solivella, Blancafort, Barberà de la Conca, Pira, Tivissa, Arnes, Bot, Vilalba dels Arcs, La Fatarella, La Torre de l'Espanyol, Benissanet, Ginestar, Rasquera, Tivenys, Aldover, Xerta, Paüls, Alfara de Carles, Prat de Comte, Caseres, La Pobla de Massaluca, Masdenverge, Freginals, La Galera, Godall, Mas de Barberans, El Perelló, Aiguamúrcia, Vila-rodona, Bràfim, Alió, Puigpelat, Vilallonga del Camp, El Morell, La Pobla de Mafumet, Perafort, El Catllar, La Riera de Gaià, Salomó, Vespella de Gaià, La Nou de Gaià, La Pobla de Montornès, Bonastre, Albinyana, Banyeres del Penedès, Llorenç del Penedès, Sant Jaume dels Domenys, Bellvei, Masllorenç, Rodonyà, Vilabella, Nulles, Valls de Torroella, Golmés, Linyola, Bellcaire d'Urgell, Ivars d'Urgell, Torregrossa, Arbeca, Vinaixa, Seròs, Aitona, Soses, Torres de Segre, Alcoletge, Torrefarrera, Rosselló, Vilanova de Segrià, Almenar, Alfarràs, Ivars de Noguera, Castelló de Farfanya, Os de Balaguer, Camarasa, Vilanova de la Barca, Térmens, Menàrguens, Albesa, Corbins, Benavent de Segrià, Gerri de la Sal, Baix Pallars, La Torre de Capdella=Torre de Capdella=La Torre de Cabdella, Senterada, Isona i Conca Dellà, Coll de Nargó, Peramola, Bassella, Pinell de Solsonès, Navès, Lladurs, Odèn, Guixers, Sant Llorenç de Morunys, Castellar de la Ribera, Les Valls de Valira, Montferrer i Castellbò, Arsèguel, Estamariu, Prullans, Martinet, Guils de Cerdanya, Bolvir, Isòvol, Das, Urús, Fontanals de Cerdanya, Ger, Meranges, Toses, Planoles, Campdevànol, Gombrèn, Vallfogona de Ripollès, Llanars, Vilallonga de Ter, Setcases, Molló, Ogassa, Les Llosses, Sant Jaume de Frontanyà"
},
"cosa_bano": {
 1: "váter=vater=wáter=water=inodoro=retrete=WC=taza=taza del váter, lavabo, ducha, bañera=bañera de hidromasaje, espejo, toalla=toallas, papel higiénico=papel de váter=papel=papel higienico, cepillo de dientes=cepillos de dientes, pasta de dientes=dentífrico=pasta dentífrica=dentifrico, jabón=jabon, champú=champu, bidé=bide, grifo, secador=secador de pelo, gel=gel de ducha, peine, cortina de ducha=cortina, alfombrilla=alfombra de baño=alfombra",
 2: "mampara, esponja, desodorante, colonia=perfume, cepillo=cepillo de pelo, escobilla=escobilla del váter, toallero, portarrollos, armario=armarito=mueble de baño, báscula=bascula=peso, cisterna, tapa del váter=tapa, papelera, ambientador, crema=cremas, acondicionador=suavizante, maquinilla=cuchilla=maquinilla de afeitar=cuchillas=afeitadora, espuma de afeitar, colutorio=enjuague bucal, hilo dental, bastoncillos=bastoncillos de algodón, algodón, compresas, tampones, cepillo eléctrico, plancha de pelo=plancha, rizador, laca, gomina, cera, crema hidratante, protector solar=crema solar, maquillaje, desmaquillante, neceser, cesto de la ropa sucia=cesto=cesta de la ropa sucia=cubo de la ropa sucia, albornoz, zapatillas, radiador=toallero eléctrico, calefactor, ventana, extractor, azulejos=baldosas=azulejo=baldosa, desagüe=desague, sumidero, tapón, alcachofa=alcachofa de la ducha=teléfono de la ducha=rociador, jabonera, dosificador=dispensador de jabón, vaso, cortaúñas, tijeras, pinzas, lima, pañuelos=kleenex, toallitas=toallitas húmedas, enchufe, luz, interruptor, bata, lejía, limpiador, desatascador, botiquín, medicinas=medicamentos, tiritas, termómetro, sales de baño, bomba de baño, velas, revistas, libro, patito de goma=patito, juguetes, gorro de ducha, jabón líquido, pastilla de jabón, mascarilla, exfoliante, champú seco, tinte, pinzas de depilar, depiladora, cera depilatoria, pintaúñas=esmalte, quitaesmalte, perchero=percha=perchas, gancho, estantería=estante=balda, repisa, taburete, cubo, fregona, termo=calentador, urinario",
 3: "espejo de aumento, colgador, organizador, cesta, caldera, monomando, llave de paso, sifón, bote sifónico, junta, silicona, rejilla, ventilador, ducha de mano, rociador de techo=ducha de lluvia, columna de ducha, hidromasaje=jacuzzi, plato de ducha, asiento de ducha, barra de apoyo=asidero, alfombrilla antideslizante, mingitorio, secamanos, dispensador de papel, papel de manos, toalla de manos, toalla de baño, toalla de cara, manopla, guante de crin, piedra pómez, sérum, tónico, agua micelar, discos de algodón, aceite corporal, loción, aftershave=after shave, brocha de afeitar, recortadora, crema depilatoria, rulos, coleteros=gomas del pelo=gomas, horquillas, pasadores, diadema, cepillo de uñas, agua de colonia, talco=polvos de talco, vaselina, crema de manos, cacao=protector labial, lentillas, líquido de lentillas, gafas, cepillo interdental, irrigador dental, tirador de la cisterna=pulsador=botón de la cisterna, cadena, lámpara=aplique, foco, claraboya, persiana, estor, encimera, lavamanos, pila, portacepillos=vaso de cepillos, portajabones, escobillero, cubo de basura, bolsas de basura, limpiacristales, rascador, escobilla de mampara, quitacal=antical, salfumán, amoniaco, estropajo, bayeta, guantes, ambientador eléctrico, incienso, difusor, popurrí, planta, cuadro, reloj, radio, altavoz, báscula digital, barra de cortina, anillas, ventosas, turbante=toalla de pelo, cepillo de espalda, esponja vegetal=lufa, jabón de Marsella, gel íntimo, copa menstrual, salvaslip, pañales, cambiador, orinal, reductor de váter=adaptador del váter, escalón, bañera de bebé, termómetro de baño, juguetes de bañera, champú anticaspa, mascarilla de pelo, aceite de pelo, espuma de pelo, protector térmico, sérum de pelo, laca de uñas, uñas postizas, pestañas postizas, rímel, pintalabios, base de maquillaje, corrector, colorete, sombra de ojos, eyeliner, brochas=brochas de maquillaje, esponja de maquillaje, crema antiarrugas, contorno de ojos, cuchilla de afeitar desechable",
 4: "rebosadero, aireador, válvula, latiguillo, flotador de la cisterna, mecanismo de descarga, ojo de buey, ventanuco, celosía, rodapié, zócalo, gresite, mármol, columna de lavabo=pie de lavabo, seno, válvula clic-clac, grifo termostático, toallero de anillo, papelera con pedal, pegatinas antideslizantes, rascador de espalda, esponja de mar, cesta de mimbre, revistero, mesita, silla, banqueta, tendedero, pinzas de la ropa, toallero de pie, toallero de puerta, gancho de puerta, pestillo, cerrojo, cerradura, llave, puerta corredera, cortina de baño, espejo con luz, espejo antivaho, armario con espejo, cajonera, botes, frascos, tarros, ampollas, parches, cremas de pies, lima de pies, piedra de pies, cortacallos, callicida, plantillas, antimosquitos, repelente, aftersun, autobronceador, cuchillas de depilar, maquinilla eléctrica, cortapelos=máquina de cortar el pelo, tijeras de pelo, cepillo de cerdas, cepillo redondo, peine de púas, lendrera, champú antipiojos, difusor de pelo, moldeador, tenacillas, cepillo alisador, rulos térmicos, redecilla, gorro de baño, gafas de piscina, bañador, chanclas, zapatillas de ducha, alfombrilla de ducha, calzador, cuña, tapón de oídos=tapones, gotas para los ojos, colirio, suero fisiológico, aspirador nasal, termómetro digital, tensiómetro, pastillero, jeringuilla, inhalador, crema solar facial, bálsamo, aloe vera, árnica, mercromina, agua oxigenada, alcohol, yodo=betadine, gasas, esparadrapo, vendas, tijeras de uñas, cortacutículas, palito de naranjo, esmalte de uñas",
 5: "llave de corte, sifón de lavabo, sifón de bañera, desagüe de la ducha, plato de ducha extraplano, mampara abatible, mampara corredera, cortina antimoho, barra telescópica, inodoro suspendido=váter suspendido, inodoro japonés, bidé japonés, washlet, tapa amortiguada, cisterna empotrada, pulsador de doble descarga, urinario sin agua, lavabo sobre encimera, lavabo de pie, lavabo suspendido, grifo de cascada, grifo de pared, grifo con sensor, ducha de vapor, sauna, baño turco, bañera exenta, bañera con patas, bañera de esquina, bañera con puerta, ducha de obra, banco de ducha, hornacina, nicho de ducha, mosaico, microcemento, resina, vinilo, papel pintado, pintura antimoho, deshumidificador, higrómetro, ventilación, rejilla de ventilación, extractor de humos, calefacción por suelo radiante=suelo radiante, toallero calefactable, lámpara de infrarrojos, espejo de maquillaje, aro de luz, enchufe de afeitadora, regleta, cargador, cepillo de dientes de viaje, portacepillos de pared, dispensador de pasta, exprimidor de pasta de dientes, organizador de maquillaje, joyero, bandeja, cesta de toallas, toallas de invitados, toallas de visita, toalla de pies, alfombrilla de pies, tapete, felpudo"
},
"juguete": {
 1: "muñeca=muñecas=muneca, pelota=balón=balon, peonza=trompo, yoyó=yoyo=yo-yo, cometa, coche teledirigido=coche de control remoto=teledirigido, Lego=legos=piezas de Lego, puzle=puzzle=rompecabezas, Barbie, peluche=peluches=osito de peluche=oso de peluche=osito, comba=cuerda, patinete, bicicleta=bici, canicas, cubo de Rubik=cubo de rubik=cubo rubik, cochecito=coches=coche de juguete=coche, tren=tren eléctrico=trenecito, Playmobil=playmobil=clicks de Famobil, muñeco",
 2: "Nenuco, Nancy, Pinypon=Pin y Pon, Tamagotchi=tamagochi, Hot Wheels, Scalextric, Action Man, Gormiti, Furby, Polly Pocket, Bratz, Monster High, LOL Surprise=LOL=muñecas LOL, Mi pequeño pony=My Little Pony, Transformers, Nerf, pistola de agua, Mr. Potato=Señor Patata, muelle=Slinky=muelle mágico, plastilina, Play-Doh=Play Doh, Tente, Meccano, Cinexin, Exin Castillos, Simon=Simón, Quimicefa, Telesketch=pizarra mágica, Barriguitas, Chabel, Baby Born, Bebés llorones=Cry Babies, Hatchimals, Beyblade, tazos, diábolo, hula hoop=aro, fidget spinner=spinner, pop it, slime=blandiblú, cocinita=cocina de juguete, carrito=carrito de bebé, sonajero, tambor, xilófono, trompeta, piano de juguete, triciclo, correpasillos, caballito de madera=caballo balancín=balancín, columpio, tobogán, cubo y pala=cubo=pala, castillo hinchable, piscina hinchable, flotador, globo=globos, pompas=pompero=pompas de jabón, walkie-talkie=walkie talkie, kit de médico=maletín de médico, casita de muñecas=casa de muñecas, caja registradora, Game Boy=Gameboy, Nintendo=Nintendo Switch, consola, dron, robot, Lego Duplo=Duplo, Mega Bloks, bloques=cubos=construcciones, tentetieso, muñeco de trapo, marioneta, títere, chapas, cromos, tabas, goma elástica=gomas, patines, monopatín=skate=skateboard, pistola, espada, escudo, disfraz, arco, tirachinas, bumerán=boomerang, frisbee=disco volador, matrioska=muñeca rusa, caleidoscopio, Jenga, Conecta 4, Twister, Tragabolas, Operación, Quién es quién, Cocodrilo sacamuelas, figuras de acción=figuras, soldaditos=soldaditos de plástico=soldados de plomo, granja de juguete, garaje de juguete, pista de coches=circuito, Ken, Max Steel, He-Man=Masters del Universo, Power Rangers, Tortugas Ninja, juego de mesa, dominó, Pokémon=cartas Pokémon, peonza Beyblade, Famosa",
 3: "Ninjago, Squishmallows, Funko=Funko Pop, Gogo's=Gogos=Crazy Bones, Littlest Pet Shop, Sylvanian Families, Micro Machines, Matchbox, Tamiya, Bakugan, Yu-Gi-Oh=cartas Yu-Gi-Oh, Bop It, Lego Technic, K'nex=Knex, Geomag, Magformers, Hama=Hama Beads, Aquabeads, pulseras de gomitas=Rainbow Loom, pelota saltarina=pelota loca=pelota de goma, pelota antiestrés, bola de nieve, Mikado=palillos chinos, Espirógrafo=Spirograph, teléfono de juguete, Fisher-Price=Fisher Price, VTech, mordedor, móvil de cuna, gimnasio de bebé=manta de actividades, cubo de actividades, mesa de actividades, torre de anillas=apilable, encajables, pelota de playa, regadera, teatro de títeres, juego de magia=kit de magia, microscopio de juguete=microscopio, telescopio, tren de madera, Brio, coche de pedales, moto eléctrica, coche eléctrico infantil, casa de Barbie, G.I. Joe, Madelman, Geyperman, Mariquita Pérez, muñeca de porcelana, recortables, boliche=balero, kendama, molinillo=molinillo de viento, silbato=pito, matasuegras, carraca, cascabel, peón, giroscopio, tangram, bola 8 mágica, squishy, arcilla, pizarra=tiza, ceras, pinturas, libro para colorear, pegatinas, Furreal, Zhu Zhu Pets, Elmo cosquillas, Peppa Pig, Patrulla Canina, Cars, Toy Story, Woody, Buzz Lightyear",
 4: "Hot Wheels City, Lego Friends, Lego City, Lego Star Wars, Lego Harry Potter, Lego Ninjago, Tamagotchi Pix, PlayStation=Play=Play Station, Xbox, Wii, Nintendo DS=DS, PSP, Game Boy Color, Tablet infantil, coche de bomberos, camión, excavadora, grúa, avión, helicóptero, barco, submarino, nave espacial, dinosaurio=dinosaurios, muñeco de dinosaurio, animales de plástico, indios y vaqueros, fuerte, castillo, Exin, piezas de madera, ábaco, cuentas, Hama beads, Pictionary, Monopoly, Uno",
 5: "Guisval, Payá=juguetes Payá, Rico, Jesmar, Airgam Boys, Juguetes Famosa, Lesly, Pepona, muñeca Pepona, muñeca de cartón, muñeca de trapo, muñeca de papel, mariquitas recortables, zootropo, taumatropo, linterna mágica, cinematógrafo de juguete, bilboquet, piñata, aro y palo, zancos, pídola, chapas de corredores, cochecitos de chapa, coche de hojalata, juguete de hojalata, juguete de cuerda, ranas de cuerda, mono de los platillos, perro que ladra, pájaro de agua=pájaro bebedor, péndulo de Newton, bola de plasma, lámpara de lava, ojos locos, pelotas de malabares, mazas, cariocas, palo del diablo, devil stick, pelota de tenis, pelota de fútbol, raqueta, pala de playa, palas, bate, guante de béisbol, canasta, portería, diana, dardos, ballesta, cerbatana, pistola de fulminantes, fulminantes, pistola de corcho, peonza de madera, trompo de madera, canica de cristal, bolindre, boliche de madera, cubilete, dados, baraja, naipes, cartas, chapas de fútbol, futbolín, billar, ping pong, air hockey, hockey de mesa, Scattergories, Hundir la flota, Cluedo, Trivial, Risk, Catan, Party & Co=Party, Tabú, Jungle Speed, Dobble, Virus, Exploding Kittens, UNO, Mikado, Cromos de fútbol, Panini"
},
})

# ── 1 de diciembre de 2026 (automático) ──
MANO.update({
"forma_morir": {
 1: "morir=morirse=muerte, palmarla=palmar=palmarse=la palmó, estirar la pata, fallecer=fallecimiento, irse al otro barrio=irse para el otro barrio, criar "
    "malvas=estar criando malvas=irse a criar malvas, pasar a mejor vida, diñarla=diñar, espichar=espicharla, cascarla=cascar, hincar el pico=clavar el "
    "pico, fenecer, perecer, expirar, irse al cielo=subir al cielo",
 2: "dejar de existir, irse=se fue=se nos fue, dejar este mundo=abandonar este mundo=irse de este mundo, descansar en paz=que en paz descanse=QEPD=Q.E.P.D.=descanse en "
    "paz=DEP=D.E.P., quedarse tieso, quedarse seco, quedarse en el sitio, irse al hoyo=ir al hoyo=acabar en el hoyo, pasar a otra vida=pasar a la otra "
    "vida, partir, defunción, óbito, deceso, dar el último suspiro=exhalar el último suspiro=exhalar=el último suspiro, entregar el alma, rendir el alma=dar el "
    "alma a Dios, irse con Dios, reunirse con el Señor, irse al más allá=el más allá, ir al otro mundo=irse al otro mundo, sucumbir, apagarse, extinguirse, "
    "caer muerto=caer redondo, quedarse pajarito, cruzar al otro lado=pasar al otro lado, llegarle la hora=le llegó la hora=le llegó su hora, salir con los "
    "pies por delante=con los pies por delante, irse para siempre, dormir el sueño eterno=el sueño eterno, descansar, cerrar los ojos para siempre, estar "
    "bajo tierra=estar enterrado, ser pasto de los gusanos=criar gusanos, irse con los angelitos=estar con los angelitos, no despertar, dejar de respirar, "
    "dejarnos=nos ha dejado=nos dejó, perder la vida, fallecido, difunto, muerto, irse al cementerio, morder el polvo, kaput=kaputt, RIP=R.I.P.",
 3: "doblar la servilleta, liar el petate, pringarla, finar, finado, occiso, desaparecer, perder la batalla, emprender el último viaje=el último viaje, "
    "hacer el último viaje, cruzar la laguna Estigia=pasar la laguna Estigia, pagar a Caronte, ver a San Pedro=llamar a la puerta de San Pedro, reunirse "
    "con sus antepasados, abandonar el mundo de los vivos, dejar de latir=se le paró el corazón, pasar a peor vida, ir al otro barrio, volver al polvo, "
    "polvo eres, ser llamado por Dios=Dios lo llamó a su lado, irse al infierno, caer en combate=caer en el campo de batalla, morir con las botas puestas, "
    "las últimas boqueadas, irse apagando, despedirse, decir adiós=adiós, irse al otro lado, tener muerte cerebral=muerte cerebral, encefalograma plano, "
    "sin constantes vitales, game over, in memoriam, requiescat in pace, en paz descanse, descanse en la gloria, irse a la tumba=bajar a la tumba, quedarse "
    "en el camino",
 4: "desencarnar, trascender, transitar, petatearse, colgar los tenis, entregar el equipo, el sueño de los justos=dormir el sueño de los justos, despedirse "
    "de este mundo, partir al encuentro del Señor, ser llamado a la casa del Padre=casa del Padre, gozar de la presencia de Dios, entrar en la gloria, "
    "ganar el cielo, estar en la gloria, pasar a la eternidad=la eternidad, nacer para el cielo, reventar",
 5: "die=to die, mourir, morire, sterben, morrer, hil, dead, muerte súbita, mors, thanatos=tánatos, óbito fetal, exitus=éxitus, exitus letalis, causar "
    "baja, pasar el Jordán, ser fiambre=fiambre, estar fiambre, quedarse fiambre, quedarse como un pajarito, cantar el gorigori, tocar a muerto, doblar las "
    "campanas",
},
"tiene_motor": {
 1: "coche=automóvil=carro, moto=motocicleta, avión, barco, camión, autobús=bus, tren, helicóptero, lancha=lancha motora=motora, tractor, "
    "cortacésped=cortacéspedes=cortadora de césped, ciclomotor=motillo=moto pequeña, furgoneta, nevera=frigorífico, lavadora",
 2: "avioneta, barco de motor, yate, moto de agua=jet ski, quad, scooter=vespa, patinete eléctrico, bicicleta eléctrica=bici eléctrica, motosierra, "
    "batidora, licuadora, secador=secador de pelo, aspiradora, ventilador, taladro, lavavajillas, secadora, microondas, robot de cocina=Thermomix, robot "
    "aspirador=Roomba, ascensor, escalera mecánica, grúa, excavadora, apisonadora, cosechadora, carretilla elevadora, cohete, nave espacial, submarino, "
    "tanque, metro, tranvía, ambulancia, coche de bomberos=camión de bomberos, taxi, autocaravana, kart, coche teledirigido, dron, maquinilla de "
    "afeitar=maquinilla, cepillo de dientes eléctrico, impresora, puerta de garaje, persiana eléctrica, bomba de agua, generador, compresor, hormigonera, "
    "quitanieves, camión de la basura, todoterreno=4x4, deportivo, Fórmula 1=F1=coche de Fórmula 1, limusina, segway, hoverboard, silla de ruedas "
    "eléctrica, scalextric, montaña rusa, noria, telesilla, teleférico, funicular, cinta de correr, aire acondicionado, campana extractora=extractor, "
    "picadora, amasadora, desbrozadora, sopladora=soplador de hojas, cortasetos, motocultor, ferry, crucero, motocarro, locomotora, AVE, jet=avión a "
    "reacción, caza=avión de combate, frigo, congelador, lavaplatos",
 3: "hidroavión, ultraligero, paramotor, autogiro, dirigible=zepelín=zeppelin, aerodeslizador=hovercraft, motonieve=moto de nieve, máquina "
    "pisanieves=pisapistas, buggy, trimoto, sidecar, minimoto, moto de cross, camión cisterna, bulldozer, retroexcavadora, motoniveladora, dumper, toro "
    "mecánico, grúa torre, montacargas, cinta transportadora, torno, fresadora, sierra circular, radial=amoladora, lijadora, batidora de varillas, disco "
    "duro, tocadiscos, reproductor de CD, vídeo=VHS, ordenador, PlayStation, impresora 3D, toldo motorizado, cama articulada, sillón relax, sillón de "
    "masaje, masajeador, depiladora, cortapelos=máquina de cortar el pelo, velero, catamarán, transatlántico, barco pesquero=pesquero, remolcador, "
    "petrolero, portaaviones, portacontenedores, zódiac=lancha neumática, Boeing, Airbus, Concorde, jumbo, Ferrari, Tesla, Seat, furgón, monovolumen, "
    "berlina, descapotable, todocamino=SUV, pick-up, camioneta, caravana con motor, tren de alta velocidad, cercanías, monorraíl, tuk-tuk, mototaxi, Furby, "
    "tren eléctrico de juguete=tren eléctrico, Lego Technic, robot, coche de juguete, molinillo de café eléctrico=molinillo eléctrico, exprimidor "
    "eléctrico, panificadora, heladera, extractor de zumo, centrifugadora, deshumidificador, purificador de aire, calefactor, secamanos, trituradora de "
    "papel=destructora de papel, abrelatas eléctrico, cuchillo eléctrico, ventilador de techo",
 4: "motor fueraborda=fueraborda, karting, dragster, monster truck, Batmóvil, DeLorean, Herbie, Rayo McQueen, Mate, grupo electrógeno, turbina, bomba de "
    "achique, depuradora de piscina=depuradora, limpiafondos, salvaescaleras, plataforma elevadora, transpaleta eléctrica, robot industrial=brazo robótico, "
    "escáner, plotter, sacacorchos eléctrico, mecedora eléctrica, hamaca para bebé, coches de choque=autos de choque, tiovivo=carrusel, atracción de feria, "
    "tren de la bruja, atornillador=destornillador eléctrico, martillo neumático, empacadora, motobomba, ordeñadora=máquina de ordeñar, pasillo rodante, "
    "puerta automática, barrera de parking, cancela automática, máquina de coser, casete=radiocasete, videoconsola, ventilador de ordenador, proyector, "
    "cinta de equipaje, lavadero de coches=túnel de lavado, máquina de café, máquina expendedora, cajero automático, cortadora de fiambre=cortafiambres, "
    "picadora de carne, rotavator, motoazada, máquina barredora=barredora, limpiadora de suelos=fregadora, motovelero, planeador con motor",
 5: "motor de cohete, Saturno V, Falcon 9, transbordador espacial=lanzadera espacial, rover marciano=Curiosity=Perseverance, batiscafo, torpedo, misil, "
    "dron submarino, satélite, estación espacial=ISS, móvil=teléfono móvil, mando de consola, cámara réflex=cámara de fotos, reloj de cuarzo, lector de "
    "DVD, disquetera, videojuego=motor gráfico, telescopio motorizado, limpiaparabrisas, elevalunas, motor de arranque, cerradura electrónica, cepillo "
    "eléctrico, irrigador dental, aspirador de mano, minipimer, mezcladora, centrifugadora de laboratorio, sierra de calar, ingletadora, cepilladora, "
    "taladro de columna, compresor de aire, pistola de pintura, hidrolimpiadora=Kärcher, bote salvavidas, aerobote, hidroala, ekranoplano, vespino, "
    "Mobylette, Derbi, Montesa, Bultaco, Sanglas, Seiscientos=Seat 600, Biscúter, Pegaso, Ebro, Barreiros, Talgo, Mercedes, BMW, Renault, Ford, Toyota, "
    "Volkswagen, Fiat",
},
"cancion_mj": {
 1: "Thriller, Billie Jean, Beat It, Bad, Smooth Criminal=Annie Are You OK, Black or White, Man in the Mirror, Heal the World, Don't Stop 'Til You Get "
    "Enough=Don't Stop Till You Get Enough, Earth Song, They Don't Care About Us, Dangerous, Rock with You, Remember the Time, You Are Not Alone, The Way "
    "You Make Me Feel",
 2: "Wanna Be Startin' Somethin'=Wanna Be Starting Something, Human Nature, P.Y.T.=PYT=Pretty Young Thing, Off the Wall, Leave Me Alone, Dirty Diana, Speed "
    "Demon, Liberian Girl, Another Part of Me, Jam, In the Closet, Who Is It, Give In to Me, Will You Be There, Scream, Childhood, Stranger in Moscow, "
    "Ghosts, Blood on the Dance Floor, HIStory=History, You Rock My World, Butterflies, Cry, Hold My Hand, Love Never Felt So Good, Ben, Rockin' Robin, Got "
    "to Be There, I Want You Back, ABC, I'll Be There, The Love You Save, Can You Feel It, Shake Your Body=Shake Your Body Down to the Ground, Blame It on "
    "the Boogie, We Are the World, Say Say Say, The Girl Is Mine, She's Out of My Life, Workin' Day and Night=Working Day and Night, This Is It, Xscape, I "
    "Just Can't Stop Loving You, Gone Too Soon, Keep the Faith, Unbreakable, Invincible, Behind the Mask, Hollywood Tonight, Breaking News, A Place with No "
    "Name, Slave to the Rhythm, Chicago, Smile, Come Together, Never Can Say Goodbye, Dancing Machine",
 3: "Do You Know Where Your Children Are, Blue Gangsta, Morphine, Is It Scary, 2 Bad, Heaven Can Wait, Whatever Happens, Threatened, Speechless, Privacy, "
    "Break of Dawn, Don't Walk Away, The Lost Children, 2000 Watts, Heartbreaker, Why You Wanna Trip on Me, She Drives Me Wild, Can't Let Her Get Away, "
    "Little Susie, Money, Tabloid Junkie, This Time Around, D.S., Just Good Friends, Get on the Floor, Burn This Disco Out, I Can't Help It, It's the "
    "Falling in Love, Girlfriend, Baby Be Mine, The Lady in My Life, One Day in Your Life, Music and Me, Farewell My Summer Love, Happy, Mama's Pearl, Ease "
    "on Down the Road, State of Shock, Torture, Eaten Alive, Much Too Soon, Best of Joy, (I Like) The Way You Love Me=The Way You Love Me, Monster, Keep "
    "Your Head Up, Loving You, Todo mi amor eres tú, Cinderella Stay Awhile, Lookin' Through the Windows, Doggin' Around, Sugar Daddy, Maybe Tomorrow, "
    "Goin' Back to Indiana, Lovely One, Heartbreak Hotel=This Place Hotel, Enjoy Yourself, Show You the Way to Go, Walk Right Now, Wait, Can You Remember, "
    "Superfly Sister, Elizabeth I Love You, Fly Away, Streetwalker, For All Time, Carousel, (I Can't Make It) Another Day, Abortion Papers, Sunset Driver",
 4: "Someone in the Dark, We've Had Enough, You Are My Life, Don't Matter to Me, Whatzupwitu, Scared of the Moon, On the Line, Beautiful Girl, We Are Here "
    "to Change the World, Someone Put Your Hand Out, Got the Hots, Al Capone, Price of Fame, Chicago 1945, Muscles, Centipede, Mind Is the Magic, Little "
    "Christmas Tree, Santa Claus Is Coming to Town, Give Love on Christmas Day, Rudolph the Red-Nosed Reindeer, Frosty the Snowman, Up on the House Top, I "
    "Saw Mommy Kissing Santa Claus, You've Got a Friend, Ain't No Sunshine, With a Child's Heart, Too Young, We're Almost There, Just a Little Bit of You, "
    "People Make the World Go Round, All the Things You Are, Morning Glow, Johnny Raven, Love Is Here and Now You're Gone",
 5: "Blues Away, Can't Get Outta the Rain, Bless His Soul, Different Kind of Lady, Things I Do for You, Everybody, Time Waits for No One, Push Me Away, "
    "Your Ways, Wondering Who, Body, One More Chance, Cheater, We Be Ballin', Fall Again, In the Back, Shout, Monkey Business, Who's Lovin' You, "
    "Zip-a-Dee-Doo-Dah, Stand, Born to Love You, I Found That Girl, Darling Dear, Little Bitty Pretty One, Corner of the Sky, Hallelujah Day, Skywriter, "
    "Get It Together, It's Too Late to Change the Time, Forever Came Today, I Am Love, Body Language, Whatever You Got I Want, Living Together, Man of War, "
    "Dreamer, Goin' Places, Even Though You're Gone, Be Not Always, Time Out for the Burglar, Tell Me I'm Not Dreamin', You Can't Win, A Brand New Day, "
    "2300 Jackson Street",
},
"personaje_sda": {
 1: "Frodo=Frodo Bolsón=Frodo Baggins, Gandalf=Gandalf el Gris=Gandalf el Blanco=Mithrandir, Gollum=Sméagol=Smeagol, Aragorn=Trancos=Elessar=Estel, "
    "Legolas, Gimli, Sam=Samsagaz=Samsagaz Gamyi=Samwise Gamgee=Sam Gamyi, Bilbo=Bilbo Bolsón=Bilbo Baggins, Sauron=el Ojo=Ojo de Sauron, Saruman, "
    "Merry=Meriadoc=Meriadoc Brandigamo, Pippin=Peregrin=Peregrin Tuk, Boromir, Arwen, Galadriel, Elrond",
 2: "Éowyn=Eowyn, Théoden=Theoden=rey Théoden, Faramir, Denethor, Gríma=Grima=Lengua de Serpiente, Éomer=Eomer, Rey Brujo=Rey Brujo de Angmar=Brujo de "
    "Angmar, Nazgûl=Nazgul=Espectros del Anillo=jinetes negros, Ella-Laraña=Ella Laraña=Shelob, Bárbol=Barbol=Treebeard, Tom Bombadil, Radagast=Radagast el "
    "Pardo, Thorin=Thorin Escudo de Roble, Smaug, Bardo=Bard, Balrog, Celeborn, Haldir, Isildur, Elendil, Gothmog, Lurtz, Azog, Bolg, Uglúk=Ugluk, Shagrat, "
    "Gorbag, Rosita Coto=Rosie=Rosita, Glorfindel, Thranduil, Tauriel, Kíli=Kili, Fíli=Fili, Balin, Dwalin, Bombur, Bofur, Bifur, Óin=Oin, Glóin=Gloin, Dori, "
    "Nori, Ori, Beorn, Sombragris=Shadowfax, Ents, orcos=orco, Uruk-hai, hobbits=hobbit, elfos=elfo, enanos=enano, trolls=troll, águilas, Boca de Sauron, "
    "Rey de los Muertos=ejército de los muertos, Morgoth=Melkor, Gil-galad, Lobelia=Lobelia Sacovilla-Bolsón, Déagol=Deagol, Cebadilla Mantecona=Mantecona, "
    "Bill el poni, Háma, Gamling, Théodred, Grishnákh=Grishnak, Gran Trasgo, Necromante=Nigromante, wargos=huargos",
 3: "Hamfast Gamyi=Tío Gamyi=el Tío, Granjero Maggot=Maggot, Fredegar Bolger=Gordo Bolger, Gildor, Bregalad=Ramaviva=Quickbeam, Ghân-buri-Ghân, Beregond, "
    "Bergil, Imrahil, Ioreth, Halbarad, Elladan, Elrohir, Erkenbrand, Baya de Oro=Goldberry, Viejo Hombre Sauce=Old Man Willow, tumularios, Guardián del "
    "Agua, Mauhúr, Snaga, Durin, Daño de Durin, Celebrimbor, Ilúvatar=Eru, Varda=Elbereth, Círdan, Anárion, Lúthien, Beren, Fëanor, Thingol, Melian, Túrin, "
    "Ungoliant, Glaurung, Eärendil, Elros, Lotho, Tom Coto, Folco, Thráin, Thrór, Dáin=Dáin Pie de Hierro, Bert Tom y Guillermo=trolls de piedra, Alfrid, "
    "Gobernador de la Ciudad del Lago=Señor de la Ciudad del Lago, Sigrid, Tilda, Bain, Olórin, Curunír, Khamûl, Señor de los Nazgûl, Brego, Hasufel, Arod, "
    "Snowmane=Crinblanca, Ted Arenas, Otho Sacovilla-Bolsón, Primula Brandigamo, Drogo Bolsón, Belladonna Tuk, Gerontius Tuk=Viejo Tuk, Bandobras "
    "Tuk=Bramadoro, Paladin Tuk, Saradoc Brandigamo, Esmeralda Tuk, Bill Helechal, Harry Madreselva, Nob, Bob, Landroval, Huorns=ucornos, Radbug",
 4: "Galdor, Erestor, Ar-Pharazôn, Míriel, Tar-Míriel, Elros Tar-Minyatur, Amandil, Meneldil, Ohtar, Valandil, Arvedui, Eärnur, Ecthelion, Turgon, "
    "Fingolfin, Fingon, Maedhros, Maglor, Celegorm, Curufin, Caranthir, Amrod, Amras, Finrod, Finarfin, Aegnor, Angrod, Gwindor, Beleg, Mablung, Húrin, "
    "Huor, Tuor, Idril, Maeglin, Eöl, Aredhel, Morwen, Ancalagon, Carcharoth, Huan, Draugluin, Thuringwethil, Manwë, Ulmo, Aulë, Yavanna, Mandos=Námo, "
    "Nienna, Oromë, Tulkas, Lórien=Irmo, Estë, Vairë, Vána, Nessa, Uinen, Ossë, Elwing",
 5: "Halbrand, Adar, Arondir, Nori Brandigamo=Nori Brandyfoot, Poppy Proudfellow, Durin IV, Disa, Bronwyn, Theo, Pharazôn, Eärien, el Extraño, Sadoc "
    "Brandyfoot, Largo Brandyfoot, Marigold, Kemen, Tar-Palantir, Elendur, Aratan, Ciryon, Thorondor, Gwaihir, Meneldor, Fram, "
    "Scatha, Eorl, Helm=Helm Mano de Hierro, Fréaláf, Brego hijo de Eorl, Baldor, Folcwine, Thengel, Fengel, Morwen de Lossarnach, Grimbold, Elfhelm, "
    "Dúnhere, Déorwine, Guthláf, Hirgon, Angbor, Forlong, Duinhir, Derufin, Dervorin, Golasgil, Hirluin, Iorlas, Ingold, Damrod, Anborn, Targon, Húrin de "
    "las Llaves, Alatar, Pallando, magos azules=Ithryn Luin, Istari, Maiar, Valar, Grimbeorn, Ufthak, Lagduf, Muzgash",
},
"ciudad_valencia": {
 1: "Valencia=València, Alicante=Alacant, Castellón=Castellón de la Plana=Castelló=Castelló de la Plana, Elche=Elx, Benidorm, Torrevieja, Gandía=Gandia, "
    "Orihuela, Dénia=Denia, Xàtiva=Játiva=Xativa, Alcoy=Alcoi, Sagunto=Sagunt, Vila-real=Villarreal=Villareal, Requena, Peñíscola=Peníscola",
 2: "Torrent, Paterna, Burjassot=Burjasot, Manises, Mislata, Alzira=Alcira, Sueca, Cullera, Ontinyent=Onteniente, Elda, Petrer=Petrel, Villena, "
    "Benicàssim=Benicasim, Vinaròs=Vinaroz, Benicarló, Burriana=Borriana, Onda, La Vall d'Uixó=Vall de Uxó=Vall d'Uixó, Morella, Altea, Jávea=Xàbia, "
    "Calpe=Calp, Villajoyosa=La Vila Joiosa, El Campello, San Vicente del Raspeig=Sant Vicent del Raspeig, Santa Pola, Crevillent=Crevillente, Novelda, "
    "Ibi, Almoradí, Callosa de Segura, Guardamar del Segura=Guardamar, Pilar de la Horadada, Alboraya=Alboraia, Catarroja, Aldaia, Alaquàs, Quart de "
    "Poblet, Xirivella, Alfafar, Silla, Picassent, Algemesí, Carcaixent, Llíria, Bétera, Puçol=Puzol, El Puig=Puig, Paiporta, Riba-roja de Túria=Ribarroja, "
    "L'Eliana, La Pobla de Vallbona, Buñol, Chiva, Cheste, Utiel, Oliva, Tavernes de la Valldigna=Tavernes, Bocairent, Cocentaina, Jijona=Xixona, Guadalest=El "
    "Castell de Guadalest, La Nucía, L'Alfàs del Pi=Alfaz del Pi, Finestrat, Moraira, Pego, Almassora=Almazora, Nules, Oropesa del Mar=Orpesa=Oropesa, "
    "Alcossebre=Alcocéber, Segorbe, Aspe, San Juan de Alicante=Sant Joan d'Alacant, Muchamiel=Mutxamel, Rojales, Godella, Moncada=Montcada, Benetússer, "
    "Massanassa, Sedaví, Picanya, Canals, Albal",
 3: "Polop, Benissa, Teulada, Ondara, Pedreguer, Gata de Gorgos, Xaló=Jalón, Callosa d'en Sarrià, Alcalà de Xivert=Alcalá de Chivert, Jérica, Vilafamés, "
    "Lucena del Cid, l'Alcora=Alcora, Betxí, Borriol, Cabanes, Torreblanca, Moncofa, Sant Mateu=San Mateo, Montanejos, Navajas, Altura, Chilches=Xilxes, "
    "Almenara, Canet d'en Berenguer, Massamagrell, Rafelbunyol, Meliana, Foios, Tavernes Blanques, Almàssera, Rocafort, Náquera, Serra, Olocau, Villar del "
    "Arzobispo, Chelva, Ademuz, Siete Aguas, Godelleta, Turís, Carlet, L'Alcúdia, Benifaió, Alginet, Almussafes, Sollana, Guadassuar, Albalat de la Ribera, "
    "Corbera, Xeraco, Xeresa, Daimús, Bellreguard, Piles, Miramar, Albaida, Aielo de Malferit, Agullent, Moixent=Mogente, La Font de la Figuera, Vallada, "
    "Montesa, Navarrés, Enguera, Ayora, Cofrentes, Cortes de Pallás, Banyeres de Mariola=Bañeres, Castalla, Onil, Tibi, Sax, Biar, Pinoso=El Pinós, "
    "Monóvar=Monòver, Agost, Monforte del Cid, Busot, Albatera, Cox, Redován, Bigastro, Catral, Dolores, San Fulgencio, Los Montesinos, San Miguel de "
    "Salinas, Orihuela Costa, El Palmar, El Saler, El Perelló, Tabarca=isla de Tabarca, Benitachell=Poble Nou de Benitatxell, Els Poblets, El "
    "Verger=Vergel, Muro de Alcoy=Muro d'Alcoi, Puerto de Sagunto=Port de Sagunt, Grau de Castelló=El Grao, Massalfassar, Albuixech, Emperador, Vinalesa, "
    "Museros, Albalat dels Sorells, Bonrepòs i Mirambell, Alfara del Patriarca",
 4: "Forcall, Vilafranca, Ares del Maestre=Ares del Maestrat, Culla, Vistabella del Maestrat, Viver, La Llosa, Ayódar, Fanzara, Villahermosa del Río, "
    "Zucaina, Castellfort, Cinctorres, Portell de Morella, Todolella, Olocau del Rey, Vallibona, Rossell, Sant Jordi, Càlig, Cervera del Maestre, Canet lo "
    "Roig, La Jana, Xert=Chert, Catí, Tírig, Albocàsser, Benassal, Atzeneta del Maestrat, Vall d'Alba, Vilanova d'Alcolea, Sierra Engarcerán, La Pobla "
    "Tornesa=Puebla Tornesa, Almedíjar, Eslida, Artana, Tales, Ribesalbes, Suera=Sueras, Gátova, Marines, Casinos, Tuéjar, Titaguas, Alpuente, Aras de los "
    "Olmos, Castielfabib, Torrebaja, Caudete de las Fuentes, Camporrobles, Sinarcas, Venta del Moro, Montserrat, Montroy, Real, Llombai, Catadau, Alfarp, "
    "Benimodo, Polinyà de Xúquer, Riola, Fortaleny, Llaurí, Favara, Guardamar de la Safor, Palmera, Real de Gandía, Villalonga, Ador, Beniarjó, Potries, "
    "Rafelcofer, Simat de la Valldigna, Benifairó de la Valldigna, Barx, Quatretonda, Llutxent, Pinet, Benicolet, Alfafara, Fontanars dels Alforins, "
    "L'Alcúdia de Crespins, Bolbaite, Chella, Anna, Estubeny, Quesa, Bicorp, Millares, Dos Aguas, Jalance, Jarafuel, Teresa de Cofrentes, Zarra, Mareny de "
    "Barraquetes, Pinedo, El Perellonet",
 5: "Aigües, Relleu, Orxeta, Sella, Penàguila, Benifallim, Alcoleja, Tárbena, Bolulla, Confrides, Benimantell, Beniardá, Benifato, Castell de Castells, La "
    "Vall de Laguar, Benigembla, Parcent, Alcalalí, Llíber, Senija, Beniarbeig, Sanet y Negrals, Benimeli, El Ràfol d'Almúnia, Tormos, Sagra, Orba, Murla, "
    "La Vall d'Alcalà, La Vall de Gallinera, La Vall d'Ebo, Planes, Gorga, Benilloba, Alcocer de Planes, Gaianes, Beniarrés, L'Orxa=Lorcha, Agres, Salinas, "
    "Algueña, La Romana, Hondón de las Nieves, Hondón de los Frailes, San Isidro, Granja de Rocamora, Rafal, Benejúzar, Jacarilla, Benferri, Algorfa, "
    "Benijófar, Formentera del Segura, Daya Nueva, Daya Vieja, Torremanzanas=La Torre de les Maçanes, Beneixama=Benejama, Cañada, Camp de Mirra, Benafer, "
    "Benlloch, Les Coves de Vinromà, Traiguera, Montán, Pavías, Torralba del Pinar, Higueras, Pina de Montalgrao, Barracas, El Toro, Bejís, Teresa, Matet, "
    "Gaibiel, Sot de Ferrer, Soneja, Azuébar, Chóvar, Algimia de Almonacid, Vall de Almonacid, Castellnovo, Geldo",
},
"pajaro": {
 1: "paloma, gorrión, águila, loro, canario, cuervo, búho, golondrina, periquito, pato, gaviota, cigüeña, colibrí, halcón, mirlo, lechuza, buitre",
 2: "urraca, jilguero, petirrojo, ruiseñor, búho real, cacatúa, guacamayo, tucán, pavo real, pavo, gallina, gallo, pollo, codorniz, perdiz, faisán, garza, "
    "grulla, cisne, ganso=oca, cormorán, pelícano, albatros, cóndor, quebrantahuesos, milano, gavilán, cernícalo, azor, ratonero, abubilla, carbonero, "
    "herrerillo, pinzón, verderón, verdecillo, estornino, tórtola, vencejo, avión común, abejaruco, martín pescador, pájaro carpintero, pito real=pito, tordo, "
    "cuco=cuclillo, alondra, colirrojo, lavandera, chochín, avutarda, emú, kiwi, ñandú, casuario, pingüino=pingüino emperador, frailecillo, mochuelo, "
    "autillo, cárabo, flamenco, avestruz, ibis, focha, ánade real=ánade, cotorra, agapornis=inseparable, ninfa, diamante mandarín, cardenal, grajo, "
    "corneja, perico, pájaro bobo, cucaburra=kookaburra, quetzal",
 3: "piquituerto, camachuelo, escribano, triguero, bisbita, collalba, roquero solitario, mirlo acuático, trepador azul, agateador, reyezuelo, curruca, "
    "carricero, zarcero, oropéndola, alcaudón, rabilargo, arrendajo, grajilla, chova piquirroja, lúgano, pardillo, gorrión molinero, pinzón real, "
    "picogordo, colirrojo tizón, tarabilla, papamoscas, mito, herrerillo capuchino, carbonero garrapinos, golondrina dáurica, avión roquero, vencejo real, "
    "carraca, torcecuello, pico picapinos, pito negro, chorlito, chorlitejo, avefría, agachadiza, becada=chocha perdiz, zarapito, aguja colinegra, "
    "archibebe, andarríos, correlimos, vuelvepiedras, ostrero, alca, arao, pardela, paíño, alcatraz, buitre leonado, buitre negro, alimoche, águila real, "
    "águila imperial=águila imperial ibérica, águila perdicera, águila calzada, águila culebrera=culebrera, aguilucho, milano real, milano negro, halcón "
    "peregrino, esmerejón, alcotán, cernícalo primilla, búho chico, búho nival, lechuza común, sisón, ganga, ortega, grulla común, calamón, rascón, polla "
    "de agua, somormujo, zampullín, garcilla bueyera, martinete, espátula, morito, cigüeñuela, avoceta, cerceta, porrón, ánsar, págalo, charrán, gaviota "
    "patiamarilla, chotacabras, mainá, cotorra argentina, cotorra de Kramer, ave del paraíso, cálao, marabú, pájaro secretario=secretario, ave lira, pájaro "
    "campana, arrendajo azul, sinsonte, tejedor, jabirú, kakapo, kea, dodo, pájaro moscón",
 4: "acentor, mosquitero, buscarla, cistícola=buitrón, ruiseñor bastardo, alzacola, colirrojo real, roquero rojo, zorzal, zorzal charlo, zorzal real, mirlo "
    "capiblanco, bigotudo, escribano soteño, escribano montesino, escribano palustre, escribano hortelano, cogujada, calandria, terrera, totovía, alondra "
    "ricotí, bisbita alpino, lavandera boyera, lavandera cascadeña, gorrión chillón, gorrión alpino, verderón serrano, serín, camachuelo trompetero, "
    "cascanueces, chova piquigualda, alcaudón dorsirrojo, alcaudón real, alcaudón común, estornino negro, estornino pinto, pico mediano, pico menor, pito "
    "real ibérico, abejero=halcón abejero, elanio azul, águila pescadora, águila moteada, aguilucho lagunero, aguilucho cenizo, aguilucho pálido, halcón de "
    "Eleonora, halcón borní, cernícalo vulgar, perdiz pardilla, perdiz moruna, faisán vulgar, urogallo, lagópodo alpino=perdiz nival, grévol, polluela, "
    "guion de codornices, focha moruna, malvasía, cerceta pardilla, pato colorado, porrón pardo, tarro blanco, tarro canelo, silbón, ánade friso, ánade "
    "rabudo, cuchara=pato cuchara, ánsar común, barnacla, eider, negrón, serreta, colimbo",
 5: "hoatzín, ave martillo, picozapato, kagú, tinamú, zopilote, aura, caracara, harpía=águila harpía, águila filipina, buitre moteado, buitre orejudo, "
    "buitre de Rüppell, cóndor de California, serpentario, ave fragata=rabihorcado, piquero, piquero patiazul, rabijunco, pingüino rey, pingüino de "
    "Humboldt, pingüino barbijo, pingüino adelia, pingüino de Magallanes, petrel, fulmar, pardela cenicienta, pardela balear, paíño europeo, albatros "
    "errante, alcatraz atlántico, cormorán moñudo, cormorán grande, anhinga, avetoro, avetorillo, garcilla cangrejera, garceta, garza real, garza imperial, "
    "garceta grande, morito común, espátula común, flamenco rosa, flamenco enano, cigüeña negra, cigüeña blanca, marabú africano, tántalo, ibis eremita, "
    "ibis escarlata, ibis sagrado, grulla coronada, grulla canadiense, grulla damisela, avutarda hubara, sisón común, alcaraván, corredor, canastera, "
    "guácharo, nictibio, trogón, momoto, jacamar, barbudo, tucán toco, pájaro paraguas, saltarín, cotinga, pitta, ave lira soberbia, pergolero, maluro, "
    "suimanga, nectarina, viuda, estrilda, capuchino, bengalí, gorrión de Java, pinzón de Darwin, pinzón cebra, canario silvestre, kiwi pardo, moa, ave "
    "elefante, alca gigante, paloma migratoria, solitario de Rodrigues, takahe",
},
"en_nevera": {
 1: "leche, huevos=huevo, yogur=yogures=yogurt, queso, mantequilla, jamón=jamón de York=jamón cocido, fruta, verdura=verduras, carne, pescado, agua, "
    "cerveza=cervezas, refresco=refrescos, embutido=embutidos, zumo",
 2: "lechuga, tomate=tomates, zanahoria=zanahorias, pollo, salchichas, bacon=beicon, chorizo, fiambre, pavo, mayonesa, ketchup=kétchup, mostaza, "
    "salsas=salsa, nata, margarina, natillas, flan, postres=postre, tarta, sobras=restos, tupper=tupperware=táper, comida, medicamentos=medicinas, "
    "insulina, vacunas=vacuna, vino blanco=vino, cava, champán, hielo, helado=helados, congelados, pizza, gazpacho, salmorejo, tortilla=tortilla de "
    "patatas, ensalada, fresas, uvas, limón=limones, pepino, pimiento, calabacín, mermelada, hummus, guacamole, aceitunas, pepinillos, anchoas, atún, "
    "mejillones, gambas, marisco, salmón, merluza, filetes, carne picada, hamburguesas, lomo, salami, fuet, mortadela, queso fresco, requesón, queso "
    "rallado, kéfir, bebida de avena=leche de avena, batido=batidos, horchata, Coca-Cola=coca cola, Red Bull, latas, masa de pizza, hojaldre=masa de "
    "hojaldre, levadura fresca=levadura, chocolate, tofu, setas, champiñones, espárragos, brócoli, coliflor, espinacas, apio, puerro, cebolleta",
 3: "leche materna, masa madre, caldo, sopa, cocido, lentejas, arroz cocido, pasta cocida, puré, croquetas, empanadillas, lasaña, canelones, paella, "
    "albóndigas, salsa de tomate=tomate frito, pesto, salsa barbacoa, alioli, salsa rosa, tzatziki, foie, paté, sobrasada, morcilla, longaniza, butifarra, "
    "cecina, pechuga de pavo, carpaccio, sushi, surimi=palitos de cangrejo, gulas, boquerones en vinagre=boquerones, salmón ahumado, huevas, caviar, "
    "ostras, almejas, nata montada, nata para cocinar, leche condensada, crema pastelera, profiteroles, tiramisú, tarta de queso=cheesecake, gelatina, "
    "arroz con leche, cuajada, petit suisse=Danonino, Actimel, Danone, yogur griego, mousse, kombucha, agua con gas, tónica, gaseosa, zumo de naranja, "
    "sidra, vermut, sangría, tinto de verano, melón, sandía, piña, mango, kiwi, cerezas, frutos rojos, arándanos, frambuesas, moras, ciruelas, melocotón, "
    "nectarina, pera, manzana=manzanas, naranja, mandarina, aguacate, berenjena, judías verdes, guisantes, alcachofas, rábanos, remolacha, col=repollo, "
    "lombarda, acelgas, rúcula, canónigos, perejil, cilantro, albahaca, hierbabuena, jengibre, ensaladilla rusa=ensaladilla, pimientos asados, escalivada, "
    "pulpo, calamares, sepia, langostinos, bogavante, cigalas, nécoras, percebes, navajas, mozzarella, burrata, ricotta, mascarpone, parmesano, brie, "
    "camembert, roquefort, feta, queso de cabra, queso crema=Philadelphia, gouda, emmental, manchego, Babybel, quesitos=La vaca que ríe",
 4: "antibiótico, jarabe, colirio, probióticos, potitos, papilla, biberón, bicarbonato, medio limón, medio aguacate, lata abierta, botella de agua, botella "
    "de vino, pizza fría, tortilla de ayer, masa de croissant, mordedor, bolsa de gel frío=gel frío, acumuladores de frío=placas de hielo, cubitos de "
    "hielo=cubitos, mascarilla facial, contorno de ojos, cremas=crema facial, aloe vera, rodajas de pepino, antifaz de gel, esmalte de uñas, carretes de "
    "fotos=carrete, cebo=cebo de pesca, gusanos para pescar, chupitos, vodka, licor de hierbas, orujo, limoncello, Jägermeister, pacharán, gin=ginebra, "
    "cerveza sin alcohol, Aquarius, Fanta, Nestea, café frío, café en lata, leche de almendras, bebida de soja=leche de soja, leche sin lactosa, leche "
    "desnatada, nata líquida, crème fraîche, yogur líquido, bífidus, Yakult, Petit, Danet, Dhul, Natillas Danone, flan de huevo, flan chino, mousse de "
    "chocolate, panna cotta, wasabi",
 5: "kimchi, chucrut, miso, tahini, mochi, edamame, ghee, manteca, tocino, panceta, pancetta, guanciale, prosciutto, pastrami, entrecot, solomillo, "
    "costillas, conejo, cordero, cochinillo, pato, codornices, hígado, callos, mollejas, riñones, sesos, carrilleras, rabo de toro, chuletas, chuletón, "
    "secreto ibérico, presa ibérica, pluma ibérica, magret de pato, foie gras, steak tartar, ceviche, poke, gyozas, rollitos de primavera, masa de "
    "empanadillas=obleas, tortillas mexicanas=tortillas de trigo, nachos con queso, salsa de queso, sriracha, salsa César, vinagreta, harina de almendra, "
    "chocolate negro, bombones, roscón de Reyes, leche fresca, leche de cabra, queso azul, cabrales, idiazábal, torta del Casar, tetilla, mahón, San Simón, "
    "zamorano, payoyo, queso de Burgos, mató, kéfir de agua, tempeh, seitán, hamburguesa vegetal, Heura, salchichas de Frankfurt, salchichón, cabeza de "
    "jabalí, chistorra",
},
})

# ── 2 de diciembre de 2026 (automático) ──
MANO.update({
"forma_trabajo": {
 1: "trabajo=trabajar, curro=currar=currelo=currele=curre, empleo, tajo, chamba=chambear, laburo=laburar, faena, oficio, puesto de trabajo=puesto, "
    "profesión, tarea=tareas, labor=labores, ocupación, currito",
 2: "quehacer=quehaceres, menester=menesteres, ganarse el pan=ganarse la vida=ganarse las habichuelas=ganarse los garbanzos, ganarse el sueldo, "
    "brega=bregar, trajín=trajinar, obligación=obligaciones, deber=deberes, cargo, plaza, función, actividad, encargo, misión, dedicación, chapuza=chapu, "
    "trabajillo=trabajito, currillo, bolo=bolos, chollo, la oficina, el despacho, la fábrica, la mina, dar el callo, doblar el lomo, partirse el lomo=romperse "
    "el lomo, deslomarse, sudar la gota gorda, echar horas, arrimar el hombro, pencar=apencar, pringar, jornada=jornada laboral, turno, contrato, "
    "negocio, sustento, pluriempleo, ocupación laboral, actividad laboral, vida laboral, carrera profesional, desempeño, servicio, gestión, cometido, "
    "empeño, esfuerzo, pega, jale, camello, brete",
 3: "fajina, afán=afanes, lidia, tráfago, ajetreo, tute=darse un tute, pegarse un tute, currazo, curradas=currada, matarse a trabajar, "
    "trabajar como un burro=trabajar como una mula, sacar adelante, ganapán, el pan nuestro de cada día, el día a día, el yugo, "
    "galeras=remar en galeras, explotación, esclavitud, la rutina, labranza, laboreo, faenar, maniobra, operación, obra, producción, rendimiento, "
    "industria, oficio y beneficio, mester, artesanía, vocación, chiringuito, bisnes=business, freelance=autónomo, emprendimiento, teletrabajo, prácticas, "
    "becario=beca, chamba chica, changa, changuita, pituto, cachuelo, chambita, chance",
 4: "job, work, travail, lavoro, Arbeit, trabalho, feina, treball, traballo, lan=lana, ofizio, labour",
 5: "ergástula, gleba, mita, encomienda, corvea, prestación personal, sextaferia, hacendera, andecha, tornapeón, auzolan, minga, tequio, faena comunal, "
    "jornal, peonada, destajo=a destajo, sudor de la frente=con el sudor de tu frente",
},
"tiene_muelle": {
 1: "colchón=colchón de muelles=colchones, bolígrafo=boli=bolígrafo retráctil, cama elástica=trampolín, sofá, grapadora, pinza=pinza de la ropa=pinzas, "
    "somier, ratonera=trampa para ratones=trampa, coche, bicicleta=bici, sillón, cama, juguete de muelle=muelle arcoíris=slinky, amortiguador=amortiguadores",
 2: "suspensión, silla de oficina=silla giratoria, moto, patinete, caja sorpresa=caja de sorpresas=jack in the box, pinza de pelo=pinza del pelo, "
    "cortaúñas, tijeras de podar, alicates, tostadora, interruptor, botón=botones, teclado, mando a distancia=mando, pistola de juguete, pistola de agua, "
    "pistola, escopeta, reloj de cuerda=reloj mecánico=reloj, despertador, cerradura, candado, pestillo, picaporte=manilla=manivela, persiana, cinta "
    "métrica=metro=flexómetro, báscula=balanza=peso, dinamómetro, caja de música, pogo saltarín=palo saltarín=saltador, columpio de muelle=balancín de "
    "muelle, mechero=encendedor, portaminas, perforadora=taladradora de papel, puerta de garaje, paraguas, linterna, pulverizador=spray, dispensador "
    "de jabón=dosificador, juguete de cuerda=coche de cuerda, pinball=máquina de pinball=flipper, sillón reclinable, olla exprés=olla a presión, embrague, "
    "freno, pedal, gatillo, cerrojo, válvula=válvulas, máquina de escribir, metrónomo, carrete de pesca=carrete, navaja automática=navaja=navaja de muelle, mosquetón, pinza de "
    "cocodrilo, pinza de cocina, clip=clip de pelo, puerta, cierrapuertas, carrito de bebé, tren de aterrizaje, motor, cisterna",
 3: "pinza sujetapapeles, pinza de papelería, llavero retráctil=llavero, enrollador, cinturón de seguridad, retractor, cerradura de puerta, "
    "pulsador=timbre, bolígrafo BIC, tapón de bañera=tapón clic, cajón de cierre suave=cajón, bisagra, "
    "bisagra de cazoleta, pinzas de barbacoa, grapadora de tapicero=grapadora de tapicería, "
    "remachadora, pistola de clavos, tensor, ballesta de camión=ballesta, muelle real, volante de reloj, cronómetro, "
    "temporizador de cocina=temporizador, reloj de pared, reloj de bolsillo, cuco=reloj de cuco, arma de "
    "fuego, rifle, revólver, cargador, pistola de aire comprimido, escopeta de feria, rifle de aire, fusil, horquilla de bicicleta=horquilla, sillín, "
    "bicicleta de montaña, coche de carreras, tren, vagón, ascensor, máquina expendedora, tragaperras=máquina "
    "muñeco de muelle, cabezón=muñeco cabezón, perrito de coche=perrito que mueve la "
    "cabeza, flexo=lámpara de flexo=flexo de escritorio=lámpara articulada, micrófono con brazo, brazo articulado, "
    "teclado mecánico, ratón=ratón del ordenador, joystick, mando de consola=mando de la play, gamepad, "
    "cama plegable, sofá cama",
 4: "válvula de seguridad, barómetro aneroide, sismógrafo, galvanómetro, amperímetro, voltímetro, "
    "relé, contactor, disyuntor, diferencial, cerradura de seguridad, bombín, cilindro de cerradura, cerradura de "
    "golpe, resbalón, cerradero, barra antipánico, picaporte de embutir, tirador de cajón, acordeón, piano, "
    "pedal de piano, pedal de batería, charles=hi-hat, caja=caja de batería, guitarra con trémolo=trémolo, puente flotante, clarinete, "
    "saxofón, trompeta, pistones, flauta travesera, oboe, fagot, crimpadora, pelador de cables, "
    "trampa para osos, cepo, sacacorchos de palanca, "
    "tenacillas, plancha de pelo, cepillo de "
    "dientes eléctrico, rizador de pestañas, sacacorchos",
 5: "regulador de buceo, pistola de buceo=fusil submarino, arpón, carabina, paracaídas, extractor de paracaídas, eyector, asiento eyectable, "
    "sismómetro, gravímetro, galvanómetro de d'Arsonval, grapadora quirúrgica, "
    "aparato de ortodoncia=ortodoncia=brackets, expansor de paladar, rodillera articulada, ortesis, "
    ""
    "electroválvula, solenoide, inyector, bomba de gasolina, carburador, distribuidor, frenos de disco, "
    "pinza de freno, zapata, tensor de cadena, cambio de marchas=cambio, desviador, tija telescópica, horquilla de suspensión, "
    "amortiguador trasero, ballesta de tractor, tractor, asiento de camión",
},
"cancion_mecano": {
 1: "Hijo de la luna=Figlio della luna=Fils de la lune, Me cuesta tanto olvidarte, Cruz de navajas, Hoy no me puedo levantar, La fuerza del destino, "
    "Mujer contra mujer=Femme contre femme, Me colé en una fiesta, Un año más, Aire, Maquillaje, Barco a Venus, Una rosa es una rosa",
 2: "El 7 de septiembre=7 de septiembre=El siete de septiembre, Dalai Lama, Naturaleza muerta, Hawaii-Bombay=Hawaii Bombay=Hawai Bombay, Laika, "
    "Los amantes, No es serio este cementerio, Perdido en mi habitación, Quiero vivir en la ciudad, Japón, Busco algo barato, "
    "Sólo soy una persona=Solo soy una persona, Héroes de la Antártida, Eungenio Salvador Dalí=Eugenio Salvador Dalí=Dalí, "
    "Dónde está el país de las hadas=El país de las hadas",
 3: "El cine, Stereosexual, Bailando salsa, Ay qué pesado=Ay que pesado, El uno el dos el tres, 1917, Tú, No hay marcha en Nueva York, Te busqué, "
    "Ya viene el sol",
 4: "Quédate en Madrid, El blues del esclavo, Hermano sol hermana luna, El lago artificial, El fallo positivo, Cuerpo y corazón",
 5: "Por la cara, El peón del rey de negras, Boda en Londres, Napoleón",
},
"personaje_asterix": {
 1: "Astérix=Asterix, Obélix=Obelix, Idéfix=Idefix=Dogmatix=el perro, Panorámix=Panoramix=Getafix=el druida, Julio César=César, "
    "Abraracúrcix=Abraracourcix=Vitalstatistix=el jefe, Cleopatra",
 2: "Asurancetúrix=Assurancetourix=Cacofonix=el bardo, Edadepiedrix=Agecanonix=Geriatrix=el anciano, "
    "Ordenalfabétix=Ordralfabétix=Unhygienix=el pescadero, Esautomátix=Cétautomatix=Fulliautomatix=el herrero, los romanos=romanos, "
    "legionarios=legionario, los piratas=piratas, Barbarroja=Barbe-Rouge=Redbeard, Falbalá=Panacea",
 3: "Karabella=Bonemine=Impedimenta, Bruto, Numerobis=Numérobis, Amonbofis, Vercingétorix=Vercingetorix, Tragicómix=Tragicomix, Baba, "
    "los jabalíes=jabalí, el centurión=centurión",
 4: "Detritus=Tulius Detritus=Tullius Detritus, Yelosubmarine=Iélosubmarine, Pepe",
 5: "Ocatarinetabelachitchix",
},
"dinosaurio": {
 1: "tiranosaurio=Tyrannosaurus rex=Tyrannosaurus=T-Rex=T. rex=tiranosaurio rex=rex, velociraptor=raptor, triceratops, diplodocus=diplodoco, "
    "brontosaurio=brontosaurus, estegosaurio=stegosaurus, braquiosaurio=brachiosaurus, iguanodón=iguanodon, espinosaurio=spinosaurus, "
    "anquilosaurio=ankylosaurus, alosaurio=allosaurus, parasaurolophus=parasaurolofus=parasaurio",
 2: "carnotaurus=carnotauro, giganotosaurus=giganotosaurio, apatosaurio=apatosaurus, paquicefalosaurio=pachycephalosaurus, deinonychus=deinonico, "
    "compsognathus=compsognato, gallimimus, dilofosaurio=dilophosaurus, argentinosaurus=argentinosaurio, baryonyx=barionix, protoceratops, oviraptor, "
    "troodon, maiasaura, hadrosaurio=hadrosaurus, ceratosaurio=ceratosaurus, megalosaurio=megalosaurus, styracosaurus=estiracosaurio, "
    "therizinosaurus=terizinosaurio, microraptor, utahraptor, mamenchisaurus, plateosaurio=plateosaurus, celofisis=coelophysis, archaeopteryx=arqueoptérix, "
    "suchomimus, edmontosaurus, corythosaurus, ornithomimus, albertosaurus, titanosaurio=titanosaurus=titanosaurios, saltasaurus, camarasaurus, "
    "supersaurus, amargasaurus, dreadnoughtus, psittacosaurus=psittacosaurio, pachyrhinosaurus, torosaurus, chasmosaurus, centrosaurus, pentaceratops, "
    "acrocanthosaurus, carcharodontosaurus, mapusaurus, majungasaurus, abelisaurio=abelisaurus, eoraptor, herrerasaurus, nodosaurio=nodosaurus, "
    "kentrosaurus, euoplocephalus, stygimoloch, dracorex, lambeosaurus, saurolophus, daspletosaurus, tarbosaurus, yutyrannus, sinosauropteryx, "
    "concavenator=Pepito, aragosaurus, turiasaurus=turiasaurio",
 3: "cryolophosaurus, irritator, guanlong, dilong, staurikosaurus, einiosaurus, sauropelta, minmi, leaellynasaura, tyrannotitan, mononykus, "
    "shuvuuia, alvarezsaurus, struthiomimus, dromiceiomimus, deinocheirus, gigantoraptor, citipati, caudipteryx, anchiornis, sinornithosaurus, "
    "dromaeosaurus, saurornitholestes, bambiraptor, austroraptor, buitreraptor, unenlagia, rugops, ekrixinatosaurus, aucasaurus, skorpiovenator, "
    "rajasaurus, masiakasaurus, noasaurus, elaphrosaurus, limusaurus, sinraptor, yangchuanosaurus, monolophosaurus, torvosaurus, afrovenator, "
    "eustreptospondylus, neovenator, fukuiraptor, australovenator, megaraptor, aerosteon, ouranosaurus, muttaburrasaurus, tenontosaurus, "
    "hypsilophodon, dryosaurus, camptosaurus, leptoceratops, zuniceratops, diabloceratops, kosmoceratops, nasutoceratops, regaliceratops, "
    "brachylophosaurus, gryposaurus, shantungosaurus, tsintaosaurus, olorotitan, charonosaurus, hypacrosaurus, prosaurolophus, scelidosaurus, "
    "scutellosaurus, gargoyleosaurus, gastonia, polacanthus, edmontonia, huayangosaurus, tuojiangosaurus, miragaia, "
    "dacentrurus, lusotitan, dinheirosaurus, lourinhanosaurus, nigersaurus, rebbachisaurus, brachytrachelopan, dicraeosaurus, barosaurus, "
    "europasaurus, giraffatitan, sauroposeidon, paralititan, patagotitan, puertasaurus, futalognkosaurus, alamosaurus, ampelosaurus, "
    "isisaurus, rapetosaurus, nemegtosaurus, opisthocoelicaudia, shunosaurus, omeisaurus, cetiosaurus, vulcanodon, massospondylus, "
    "riojasaurus, lufengosaurus, anchisaurus, thecodontosaurus, efraasia, saturnalia, pisanosaurus, lesothosaurus, heterodontosaurus, "
    "fruitadens, tianyulong, kulindadromeus, yinlong, zuul, wendiceratops, spinophorosaurus",
 4: "pelecanimimus, europelta, demandasaurus, galvesaurus, losillasaurus, tastavinsaurus, arenysaurus, blasisaurus, pararhabdodon, lirainosaurus, "
    "morelladon, proa=proa valdearinnoensis, garumbatitan, qunkasaura, iberospinus, vallibonavenatrix, camarillasaurus, delapparentia, "
    "magnamanus, iguanodon bernissartensis, mantellisaurus, barilium, hypselospinus, valdosaurus, eotyrannus, neovenator salerii, "
    "riparovenator, ceratosuchops, vectaerovenator, iberomesornis, concornis, eoalulavis, noguerornis, aves=ave=pájaro=pájaros",
 5: "dinosaurios avianos, terópodo=terópodos, saurópodo=saurópodos, ornitópodo=ornitópodos, ceratopsio=ceratópsidos, hadrosáuridos, "
    "anquilosáuridos, estegosáuridos, dromeosáuridos, tiranosáuridos, abelisáuridos, espinosáuridos, carcarodontosáuridos, "
    "prosaurópodos, saurisquios, ornitisquios, nanotyrannus, tyrannosaurus bataar, velociraptor mongoliensis, spinosaurus aegyptiacus, "
    "megalosaurus bucklandii",
},
"ciudad_eeuu": {
 1: "Nueva York=New York=NY=NYC, Los Ángeles=Los Angeles=LA, Chicago, Miami, San Francisco, Las Vegas, Washington=Washington D.C.=Washington DC, "
    "Boston, Houston, Orlando, Seattle, Nueva Orleans=New Orleans, Filadelfia=Philadelphia, Dallas, Detroit",
 2: "San Diego, Atlanta, Denver, Phoenix, Austin, San Antonio, Nashville, Memphis, Baltimore, Pittsburgh, Cleveland, Minneapolis, Saint Louis=San "
    "Luis=St. Louis, Kansas City, Portland, Salt Lake City, Sacramento, San José=San Jose, Oakland, Honolulu, Anchorage, Indianápolis=Indianapolis, "
    "Milwaukee, Cincinnati, Columbus, Charlotte, Tampa, Jacksonville, Fort Lauderdale, Cayo Hueso=Key West, Santa Mónica=Santa Monica, Malibú=Malibu, "
    "Beverly Hills, Pasadena, Santa Fe, Albuquerque, Tucson, El Paso, Oklahoma City, Buffalo, Newark, Atlantic City, Miami Beach, Palm Beach, Hollywood, "
    "Springfield, Scranton, Fort Worth, Long Beach, Anaheim, Berkeley, Palo Alto, Cupertino, Santa Bárbara=Santa Barbara, Palm Springs, Reno, "
    "Boise, Tallahassee, Charleston, Savannah, Richmond, Raleigh, Louisville, Omaha, Des Moines, Albany, Princeton, Cambridge, Hartford, Providence, "
    "Annapolis, Aspen, Boulder, Colorado Springs, Daytona Beach, Cabo Cañaveral=Cape Canaveral, Roswell, Juneau, Fresno, Tulsa, Birmingham, Little Rock",
 3: "Spokane, Tacoma, Toledo, Dayton, Akron, Arlington, Plano, Corpus Christi, Laredo, Lubbock, Amarillo, Galveston, Wichita, Jackson, Montgomery, "
    "Mobile, Baton Rouge, Shreveport, Knoxville, Chattanooga, Columbia, Greenville, Durham, Chapel Hill, Wilmington, Dover, Trenton, Salem, Rochester, "
    "Syracuse, Ithaca, Burlington, Augusta, Concord, Manchester, Worcester, Madison, Green Bay, Ann Arbor, Grand Rapids, Lansing, Flint, Fort Wayne, "
    "South Bend, Peoria, Rockford, Aurora, Naperville, Cedar Rapids, Sioux Falls, Fargo, Bismarck, Billings, Cheyenne, Helena, Fairbanks, Hilo, "
    "Carson City, Henderson, Mesa, Scottsdale, Tempe, Flagstaff, Sedona, Vail, Monterey, Napa, Sausalito, San Luis Obispo, Bakersfield, Riverside, "
    "San Bernardino, Irvine, Santa Ana, Stockton, Modesto, Eugene, Olympia, Bellevue, Redmond, Missoula, Laramie, Provo, Ogden, Las Cruces, Taos, "
    "Lincoln, Topeka, Jefferson City, Frankfort, Harrisburg, Allentown, Erie, Hershey, Gettysburg, Lancaster, Camden, Jersey City, Hoboken, Yonkers, "
    "New Haven, Stamford, Bridgeport, Mountain View, Sunnyvale, Santa Clara, Fort Myers, Naples, Sarasota, St. Petersburg=Saint Petersburg, Pensacola, "
    "Gainesville, Clearwater, Boca Ratón=Boca Raton, Hialeah, Coral Gables, Kissimmee, Biloxi, Tuscaloosa, Huntsville, Macon, Athens, Asheville, "
    "Myrtle Beach, Virginia Beach, Alexandria, Norfolk, Williamsburg, Charlottesville, Lexington, Duluth, Saint Paul=St. Paul, Iowa City, Davenport, "
    "Branson, Waco, Brownsville, McAllen, Midland, Odessa, Abilene, Beaumont, Denton, Frisco, Irving, Norman, Yuma, Tombstone, Deadwood, Rapid City, "
    "Park City, Moab, Bozeman, Sitka, Ketchikan, Lahaina, San Agustín=St. Augustine=Saint Augustine, Los Álamos=Los Alamos, Santa Cruz, Sonoma, "
    "Carmel=Carmel-by-the-Sea, Santa Rosa, Fremont, Glendale, Burbank, Torrance, Inglewood, Compton, Huntington Beach, Newport Beach, Laguna Beach, "
    "Oceanside, Chula Vista, Durango, Key Largo, Islamorada, Nantucket",
 4: "Evanston, Joliet, Champaign, Bloomington, Gary, Evansville, Youngstown, Canton, Dubuque, Sioux City, Independence, Hot Springs, Fayetteville, "
    "Bentonville, Texarkana, Killeen, Round Rock, Garland, Lawton, Laughlin, Nogales, St. George, Coeur d'Alene, Pocatello, Great Falls, Kalispell, "
    "Kodiak, Nome, Kahului, Kailua, Pearl City, Chico, Redding, Eureka, Vallejo, Hayward, Alameda, Ontario, Pomona, Palmdale, Victorville, Barstow, "
    "Needles, Temecula, Escondido, Paterson, Elizabeth, Lowell, Somerville, Quincy, Plymouth, Newport, "
    "Portsmouth, Bangor, Montpelier, Pierre, Roanoke, Lynchburg, Morgantown, Wheeling, Huntington, Greensboro, Winston-Salem, "
    "Spartanburg, Valdosta, Ocala, Lakeland, Panama City, Destin, "
    "Key Biscayne, Homestead, Doral, Aventura, Weston",
 5: "Truth or Consequences, Intercourse, Boring, Hell, Santa Claus, Paris Texas, Roma Texas, Madrid Nuevo México, "
    "Cordova, Mesquite, Pflugerville, Hialeah Gardens, Sweetwater, Opa-locka, Tamiami, "
    "Kalamazoo, Walla Walla, Punxsutawney, Kennebunkport, Cooperstown, Woodstock, Bethlehem, Nazareth, Lititz",
},
"en_colegio": {
 1: "pizarra=encerado, tiza=tizas, pupitre=pupitres=mesa=mesas, silla=sillas, profesor=profesora=profe=maestro=maestra=profesores, alumno=alumnos=niños="
    "estudiantes, libro=libros=libros de texto, cuaderno=libreta, mochila, lápiz, bolígrafo=boli, goma=goma de borrar, patio, recreo, clase=aula=aulas, "
    "director=directora, deberes, examen=exámenes",
 2: "estuche, sacapuntas, regla, compás, tijeras, pegamento, rotuladores, ceras=ceras de colores, lápices de colores=pinturas, plastilina, mapa=mapas, "
    "globo terráqueo=bola del mundo, papelera, perchas=percha, gimnasio, pista de fútbol=campo de fútbol, canasta=canastas, porterías=portería, "
    "columpios, tobogán, comedor, cocina, biblioteca, laboratorio, secretaría, conserje=conserjería, sala de profesores, jefe de estudios, baños=aseos="
    "lavabos=servicios=váter, fuente, timbre=sirena, reloj, ordenador=ordenadores, pizarra digital=pizarra electrónica, proyector, uniforme, chándal, "
    "bocadillo=almuerzo, merienda, notas=boletín de notas, agenda, horario, compañeros=compis, amigos, tutor=tutora, orientador=orientadora, excursión=excursiones, "
    "extraescolares, castigo, enfermería, botiquín, pasillo, escaleras, ascensor, taquillas, corcho=tablón de anuncios, murales, calendario, bandera, "
    "fotocopiadora, fotocopias, folios, cartulina, papel, típex=corrector, subrayador=fluorescente, borrador, carpeta, archivador, diccionario, "
    "calculadora, flauta=flauta dulce, balón=pelota, colchonetas, asignaturas, matemáticas, lengua, inglés, educación física=gimnasia, música, "
    "plástica=dibujo, religión, piojos, chicles=chicle, padres, ventanas, puerta",
 3: "plinto, potro, espalderas, cuerdas, conos, aros, comba=cuerda de saltar, huerto=huerto escolar, arenero, valla, verja, parking, autobús escolar=ruta, "
    "monitor de comedor=monitora de comedor=monitores, cocinera, limpiadora, AMPA, bancos=banco, salón de actos, escenario, auditorio, pabellón, polideportivo, "
    "vestuarios, duchas, frontón, porche, aula de música, aula de informática, aula de plástica, logopeda, PT=pedagogía terapéutica, AL=audición y lenguaje, "
    "secretario, inspector, claustro, consejo escolar, delegado=delegada, subdelegado, orla, graduación, carnet de estudiante, fiesta de fin de curso, "
    "función de Navidad, belén, carnaval, semana cultural, mesa del profesor, tarima, ábaco, regletas, mapas mudos, esqueleto, microscopio, probetas, "
    "maqueta, chinchetas, celo, grapadora, clips, perforadora, pañuelos, jabón, papel higiénico, gel hidroalcohólico, extintor, salida de emergencia, "
    "simulacro, alarma, objetos perdidos, trofeos, vitrina, radiador=calefacción, persianas, cortinas, plantas, fila=filas, lista=pasar lista, "
    "cuadernillos Rubio=Rubio, ciencias, ciencias naturales=naturales, ciencias sociales=sociales, historia, geografía, francés, valenciano, catalán, "
    "gallego, euskera, tecnología, física, química, biología, filosofía, latín, informática, tutoría, matón=matones=abusón, empollón, el gracioso de la clase, "
    "capilla, crucifijo, cura=monja=monjas, psicólogo, cuidador, director pedagógico, rincón de lectura, asamblea, "
    "pizarra blanca, rotuladores de pizarra, mesa de ping-pong, futbolín, máquina expendedora, cantina, bar, cafetería, kiosco, chuches",
 4: "matraz, mechero Bunsen, tubo de ensayo, bata de laboratorio, gafas de protección, lupa, tabla periódica, póster de los planetas, mapa de España, "
    "letras imantadas, abecedario, cuadro de honor, libro de escolaridad, expediente, boletín de faltas, parte=partes=parte de incidencias, "
    "expulsión, jefatura, buzón de sugerencias, olimpiadas, convivencias, viaje de fin de curso=viaje de estudios, granja escuela, colonias, "
    "campamento, recuperación=recuperaciones, selectividad, evaluación, trimestre, boletín, reunión de padres=tutoría con padres, carné de biblioteca, "
    "préstamo de libros, banco de libros, comedor escolar, menú del día, bandeja, cubiertos, lavavajillas, cocinero, conserje de noche, "
    "sereno, vigilante, cámaras de vigilancia, aparcabicis, patinetes, bicicletas, mochila de ruedas=trolley, taquilla con candado, "
    "cuarto de limpieza, almacén, cuarto de calderas, sótano, azotea, gradas, pista de atletismo, foso de arena, valla de salto, vallas, testigo, "
    "cronómetro, silbato, pito, petos, picas, ladrillos de psicomotricidad, sala de psicomotricidad, rincones",
 5: "orla de graduación, anuario, himno del colegio, escudo del colegio, lema, patrón del colegio, fiesta del patrón, san José de Calasanz, "
    "agustinos, escolapios, maristas, jesuitas, salesianos, teresianas, ursulinas, "
    "plan de convivencia, mediadores, "
    "alumno ayudante, consejo de delegados, comisión de convivencia, plan lector, proyecto educativo, cuaderno del profesor, "
    "Séneca, Raíces, Educamos, iPasen, ClassDojo, Google Classroom=Classroom, Moodle, Aula Virtual, Snappet, Smile and Learn, libro digital, "
    "tablet=tableta=tabletas, Chromebook, carro de portátiles",
},
})

MANO.update({
"forma_dormir": {
 1: "dormir, sobar=sobarla=sobando, echar una siesta=siesta=siestecita=echarse la siesta, echar una cabezada=cabezada=cabezadita=echar una cabezadita, "
    "descansar=descanso, planchar la oreja=planchar oreja, roncar, echarse=echarse un rato, acostarse, irse a la cama=ir a la cama, dormirse=quedarse "
    "dormido=quedarse frito=frito, quedarse sopa=sopa, mimir=a mimir=hacer mimir, sueño, reposar=reposo, dormitar, sestear, echarse a dormir, meterse "
    "en la cama",
 2: "estar frito, caer rendido=caer redondo=caer como un tronco, dormir como un tronco=como un tronco, dormir como un lirón=como un lirón, dormir como "
    "un bebé=como un bebé, dormir como una marmota=como una marmota, dormir a pierna suelta=a pierna suelta, irse al sobre=sobre, meterse en el sobre, "
    "irse a la piltra=piltra, irse al catre=catre, irse a la camita, hacer nono=nono, ronquido=ronquidos, dar una cabezada, pegar una cabezada, dar una "
    "cabezadita, echar una siestita, siesta del carnero, siesta de pijama y orinal=siesta de pijama, power nap, echar un sueñecito=sueñecito, pegar "
    "ojo, cerrar los ojos, conciliar el sueño, coger el sueño, caer en los brazos de Morfeo=brazos de Morfeo=Morfeo, estar en los brazos de Morfeo, "
    "echarse a la bartola=a la bartola, tumbarse, recostarse, hibernar=hibernación, pernoctar, roncar como un oso, frito en el sofá, quedarse "
    "traspuesto=traspuesto, dar cabezadas, cabecear, amodorrarse=modorra, adormilarse=adormilado, adormecerse, aletargarse=letargo, sopor, duermevela, "
    "estar k.o.=k.o.=KO, apagarse, zzz=zzzz, estar sobado=sobado, quedarse sobado, dormido, dormilón, ir a dormir, a dormir, a la cama",
 3: "sornar=sorna, clapar=clapar un rato, la cama me llama, echar un sueño, coger la postura, dormir la mona=la mona, dormir la siesta, siesta canaria, "
    "siesta express, cabezada de autobús, dormir con los angelitos=con los angelitos=soñar con los angelitos, contar ovejas=contar ovejitas, irse a "
    "soñar, soñar, apalancarse, quedarse roque=roque, estar roque, quedarse grogui=grogui, quedarse pajarito, dormir del tirón=del tirón, dormir como "
    "un ceporro=como un ceporro, ceporro, dormir como un leño=como un leño, dormir como un santo, dormir como un angelito, dormir como un niño, dormir "
    "como un oso, dormir como una piedra=como una piedra, dormir como un cesto, hacer la meridiana=meridiana, yacer, encamarse, guardar cama, "
    "reclinarse, transpuesto, adormilarse un rato, dormir de pie, dormir con un ojo abierto, la camita, al sobre, al catre, a la piltra, buenas noches, "
    "apagar la luz",
 4: "estar en el quinto sueño=quinto sueño, estar en el séptimo sueño=séptimo sueño, sueño profundo, sueño reparador, sueño de los justos=dormir el "
    "sueño de los justos, fase REM=REM, microsueño=microsueños, sueño ligero, estar KO, cabeceo, modorrear, sestear la comida, remolonear=remolonear en "
    "la cama, roncar como un tractor, dormir más que las ovejas=más que las ovejas, encamado",
 5: "irse con la almohada=consultar con la almohada, consultarlo con la almohada, entregarse a Morfeo, abrazar a Morfeo, rendirse al sueño, caer en el "
    "sopor, hacer noche=hacer noche en, dormir al raso=al raso, dormir a la intemperie, vivaquear=vivac, hacer vivac, dormir la siesta del borrego, "
    "siesta del borrego, siesta del perro, siesta del canónigo, dormir en el Señor=dormirse en el Señor, descansar en paz",
},
"tiene_mango": {
 1: "sartén=sarten=sartenes, cuchillo=cuchillos, cazo, paraguas, martillo, escoba, fregona, raqueta, destornillador, cuchara, tenedor, hacha, pala, "
    "cepillo de dientes=cepillo, espátula, cucharón, peine",
 2: "cafetera, sacacorchos, abrebotellas, pelador, rallador, colador, batidor=varillas, rodillo, cuchilla, navaja, tijeras, sierra, serrucho, lima, "
    "llave inglesa, alicates, tenazas, maza, mazo, piqueta, pico, azada, rastrillo, horca, guadaña, hoz, machete, espada, sable, florete, katana, "
    "puñal, daga, bate de béisbol=bate, palo de golf, palo de hockey=stick, pala de pádel=pala de padel, pala de ping-pong=raqueta de ping-pong=pala de "
    "pimpón, cepillo del pelo, secador=secador de pelo, plancha, plancha del pelo=plancha de pelo, rizador=tenacillas, maquinilla=cuchilla de "
    "afeitar=maquinilla de afeitar, brocha, pincel, rodillo de pintar, espumadera, cuchara de palo=cuchara de madera, pinzas de cocina, tabla de "
    "cortar, mortero, mano del mortero, cortapizzas, paleta, llana, paleta de albañil, recogedor, plumero, desatascador, escobilla=escobilla del váter, "
    "mopa, bastón, látigo, fusta, antorcha, linterna, lupa, espejo de mano, matamoscas, cazamariposas, red, salabre, caña de pescar=caña, palanca de "
    "cambios=palanca, taladro, lijadora, soldador, pistola de silicona, pala de nieve, sacho, escardillo, podadera=tijeras de podar, cuchillo jamonero, "
    "cuchillo de cocina, hacha de cocina",
 3: "escoplo, formón, gubia, cincel, buril, punzón, berbiquí, barrena, garlopa, cepillo de carpintero, martillo de carpintero, mazo de goma, maceta, "
    "almádena, marra, porra, cachiporra, porra de policía, nunchaku, tomahawk, alabarda, lanza, tridente, mazo de croquet, palo de polo, palo de "
    "lacrosse, bate de críquet, raqueta de bádminton, raqueta de squash, raqueta de frontenis, pala de playa, palas, cesta punta=xistera, maza de "
    "malabares=mazas, bastón de esquí, piolet, bate de softball, palo de hurling, wok, cazo de leche, cacillo=cacito, cucharón de sopa, cazo para "
    "servir, pinzas de barbacoa, tenedor de barbacoa, pasapurés, prensa de ajos=prensa ajos, exprimidor manual, cuchara de helado=cuchara heladera, "
    "afilador, chaira, cuchillo de pan, cuchillo de untar, cuchillo de mantequilla, hachuela, cuchilla de carnicero=macheta, mano de almirez=almirez, "
    "majadero, pilón, batidora de mano=minipimer, rallador de queso, mandolina, cepillo de ropa, cepillo de baño, esponja con mango, rascador de "
    "espalda=rascador, calzador, cepillo de uñas, plancha de vapor, escoba de bruja, cepillo barrendero, haragán, limpiacristales, rasqueta, espátula "
    "de pintor, sartén eléctrica, sartén de hierro, mazo de juez=martillo de juez, mazo de subasta, cetro, maza ceremonial, varita, báculo, cayado, "
    "tirachinas, cimitarra, estoque, machete de cocina, cuchillo de caza, hacha de leñador, motosierra",
 4: "azuela, hachuela de carnicero, tranchete, chaveta, cizalla, cortafrío, sacabocados, remachadora, grapadora de tapicero, pistola de calor, pistola "
    "de pintura=pulverizador, soplete, llave de vaso, carraca, llave dinamométrica, destornillador de estrella, destornillador plano, sacaclavos, pata "
    "de cabra=palanqueta, desbrozadora, cortasetos, azadón, binadora, plantador, trasplantador, laya, bieldo, horquilla, garabato, gancho, bichero, "
    "arpón, salabardo, remo, bomba de bicicleta=bomba de inflar, inflador, sartén de asar castañas, tostador de castañas, parrilla con mango, cuchara "
    "de servir, cuchara de pasta, cuchara sopera, cucharilla, tenedor de trinchar, cuchillo de trinchar, palita de tartas=pala de tarta, pala de "
    "pescado, pala de pizza, pala de horno, batidor de globo, rasera, colador de té, filtro de café, cafetera italiana=moka, cafetera de émbolo, jarra "
    "medidora, cucharón de ponche, cucharón de helado, paleta de pintor, brocha de afeitar, peine de púas, cardador, carda, estrigilo, cepillo de "
    "caballo=bruza, almohaza, fusta de jockey, vara, garrote, palo de escoba, porra extensible, tonfa, espada láser=sable láser, Mjolnir, martillo de "
    "Thor",
 5: "bisturí, fórceps, espéculo, depresor, otoscopio, martillo de reflejos, oftalmoscopio, laringoscopio, abrebocas, espejo de dentista, sonda de "
    "dentista, cureta, escalpelo, lanceta, cauterio, estilete, bayoneta, hacha de bombero=hacha de incendios, alabarda de guardia suizo, mangual, maza "
    "de armas, martillo de guerra, kukri, tantō, wakizashi, gladio, falcata, espadón, mandoble, khopesh, kama, sai, badil, atizador, fuelle, pala de "
    "chimenea, tenazas de chimenea, calentador de cama, plancha de carbón, apagavelas, matacandelas, bastón de mando, sonajero, maraca=maracas, mazo de "
    "bombo, campanilla",
},
"cancion_estopa": {
 1: "La raja de tu falda=Por la raja de tu falda, Como Camarón, Tu calorro, Me falta el aliento, Vino tinto, Pastillas de freno, Partiendo la pana",
 2: "Ya no me acuerdo, Cacho a cacho, El del medio de los Chichos, Exiliado en el lavabo, Suma y sigue, Poquito a poco, Hemicraneal, Fuente de energía, "
    "Run run=Run run run, Malabares, Destrangis in the night=Destrangis, Fuego, Tragicomedia, Cuando amanece, Gafas de rosa, Vacaciones",
 3: "",
 4: "",
 5: "",
},
"personaje_anhqv": {
 1: "Emilio=Emilio Delgado=el portero, Belén, Juan Cuesta=Juan=el presidente, Paloma=Paloma Hurtado, Mauri=Mauricio, Vicenta, Marisa, Concha=Doña "
    "Concha, Mariano=Mariano Delgado, Lucía, Roberto, Alicia=Alicia Sanz, Fernando=Fernando Navarro",
 2: "Natalia=Natalia Cuesta, José María=Josemi=José Mari=José María Cuesta, Armando, Paco=el del videoclub, Andrés=Andrés Guerra, Isabel=Isabel la Pija",
 3: "",
 4: "",
 5: "",
},
"ciudad_cyl": {
 1: "Valladolid, Burgos, León, Salamanca, Segovia, Ávila=Avila, Soria, Palencia, Zamora, Ponferrada, Miranda de Ebro, Aranda de Duero, Medina del "
    "Campo, Astorga",
 2: "San Andrés del Rabanedo, Laguna de Duero, Béjar, Ciudad Rodrigo, Benavente, Toro, La Bañeza, Villablino, Bembibre, Medina de Rioseco, Tordesillas, "
    "Peñafiel, Arroyo de la Encomienda, Simancas, Íscar=Iscar, Cuéllar=Cuellar, El Espinar, San Ildefonso=La Granja=La Granja de San Ildefonso, "
    "Sepúlveda, Pedraza, Riaza, Ayllón, Coca, Arévalo, Las Navas del Marqués, El Barco de Ávila, Arenas de San Pedro, Piedrahíta, Madrigal de las Altas "
    "Torres, Almazán, El Burgo de Osma=Burgo de Osma, San Leonardo de Yagüe, Ágreda, Medinaceli, Covarrubias, Lerma, Briviesca, Villarcayo, Medina de "
    "Pomar, Frías, Santo Domingo de Silos=Silos, Atapuerca, Salas de los Infantes, Guardo, Aguilar de Campoo, Saldaña, Venta de Baños, Dueñas, Carrión "
    "de los Condes, Villamuriel de Cerrato, Frómista, Villalpando, Puebla de Sanabria, Fermoselle, Alba de Tormes, La Alberca, Candelario, Ledesma, "
    "Guijuelo, Peñaranda de Bracamonte, Santa Marta de Tormes, Villares de la Reina, Carbajosa de la Sagrada, Riaño, Sahagún, Valencia de Don Juan, "
    "Villafranca del Bierzo, Cacabelos, Valderas, Mansilla de las Mulas, Boñar, La Robla, Cistierna, Sabero, Villaquilambre, Urueña, Olmedo, Portillo, "
    "Tudela de Duero, Cigales, Zaratán, Rueda, Nava del Rey, Mayorga, Villalón de Campos, Villanubla",
 3: "Valverde del Majano, Palazuelos de Eresma, La Lastrilla, Nava de la Asunción, Carbonero el Mayor, Cantalejo, Navafría, Villacastín, Turégano, "
    "Maderuelo, Fuentepelayo, Navas de Oro, Sotosalbos, Torrecaballeros, La Losa, Ortigosa del Monte, Otero de Herreros, Martín Muñoz de las Posadas, "
    "Santa María la Real de Nieva, Bernardos, Candeleda, Sotillo de la Adrada, La Adrada, Piedralaves, Cebreros, El Tiemblo, Mombeltrán, Guisando, "
    "Navaluenga, Burgohondo, Fontiveros, Bonilla de la Sierra, Navarredonda de Gredos, Hoyos del Espino, Solana de Ávila, El Hornillo, Muñana, "
    "Muñogalindo, Covaleda, Duruelo de la Sierra, Navaleno, Vinuesa, Garray, Calatañazor, Berlanga de Duero, Gormaz, Langa de Duero, Ólvega, Ucero, "
    "Golmayo, Los Rábanos, Abejar, Castilruiz, Retortillo de Soria, Morón de Almazán, Arcos de Jalón, Santa María de Huerta, Deza, Belorado, "
    "Castrojeriz, Sasamón, Oña, Poza de la Sal, Espinosa de los Monteros, Orbaneja del Castillo, Puentedey, Peñaranda de Duero, Roa, Gumiel de Izán, "
    "Quintanar de la Sierra, Huerta de Rey, Villadiego, Melgar de Fernamental, Pancorbo, Valle de Mena, Trespaderne, Quintanilla de las Viñas, "
    "Villasandino, Pradoluengo, Ibeas de Juarros, Villalbilla de Burgos, Quintanadueñas, Tardajos, Cardeña, Paredes de Nava, Becerril de Campos, "
    "Osorno, Herrera de Pisuerga, Cervera de Pisuerga, Velilla del Río Carrión, Baltanás, Astudillo, Ampudia, Torquemada, Villada, Villarramiel, "
    "Grijota, Magaz de Pisuerga, Barruelo de Santullán, Monzón de Campos, Palenzuela, Camarzana de Tera, Santibáñez de Vidriales, Morales del Vino, "
    "Fuentesaúco, Villaralbo, Moraleja del Vino, Bermillo de Sayago, Alcañices, Tábara, San Cebrián de Castrotorafe, Villanueva del Campo, Castronuevo, "
    "Corrales del Vino, Galende, Ribadelago, Vitigudino, Lumbrales, Mogarraz, Miranda del Castañar, San Martín del Castañar, Sequeros, Linares de "
    "Riofrío, Tamames, Macotera, Cantalapiedra, Babilafuente, Doñinos de Salamanca, Cabrerizos, Terradillos, Castellanos de Moriscos, Aldeatejada, "
    "Fuenteguinaldo, Martiago, Herguijuela de la Sierra, Valero, Monleón, Garcibuey, La Fuente de San Esteban, Calvarrasa de Abajo, Molinaseca, Fabero, "
    "Toreno, Toral de los Vados, Camponaraya, Carracedelo, Villadecanes, Las Médulas, Castrillo de los Polvazares, Hospital de Órbigo, Veguellina de "
    "Órbigo, Santa María del Páramo, Villamañán, Villarejo de Órbigo, Carrizo de la Ribera, Trobajo del Camino, Navatejera, La Virgen del Camino, "
    "Valverde de la Virgen, Onzonilla, Santovenia de la Valdoncina, Sariegos, Vegacervera, La Pola de Gordón, Matallana de Torío, Puebla de Lillo, "
    "Burón, Prioro, Oseja de Sajambre, Posada de Valdeón, Caín, Laguna de Negrillos, Valdevimbre, Ardón, Gradefes, Grajal de Campos, Villalobos, "
    "Fuensaldaña, Mucientes, Renedo de Esgueva, Boecillo, La Cistérniga, Santovenia de Pisuerga, Viana de Cega, Aldeamayor de San Martín, Pedrajas de "
    "San Esteban, Mojados, Serrada, La Seca, Pollos, Castronuño, Alaejos, Villalar de los Comuneros, Wamba, Montealegre de Campos, Castromonte, Valoria "
    "la Buena, Quintanilla de Onésimo, Pesquera de Duero, Valbuena de Duero, Curiel de Duero, Torrelobatón, Villanueva de Duero, Matapozuelos, "
    "Villabrágima, Tiedra, Bocigas, Fuente el Sol",
 4: "Ojos Albos, Pajares de Adaja, Gotarrendura, Mingorría, Hoyocasero, Navalperal de Pinares, Peguerinos, Santa Cruz de Pinares, Navalosa, "
    "Serranillos, Pedro Bernardo, Lanzahíta, Casavieja, Gavilanes, Mijares, Villarejo del Valle, Cuevas del Valle, San Esteban del Valle, Santa Cruz "
    "del Valle, Poyales del Hoyo, Yanguas, Vozmediano, Montenegro de Cameros, Villar del Río, San Pedro Manrique, Almarza, Molinos de Duero, Salduero, "
    "Caracena, Rello, Montejo de Tiermes, Recuerda, Andaluz, Fuentepinilla, Quintana Redonda, Tardelcuende, Matamala de Almazán, Hontoria del Pinar, "
    "Neila, Barbadillo del Mercader, Canicosa de la Sierra, Regumiel de la Sierra, Palacios de la Sierra, Vilviestre del Pinar, Mecerreyes, Tordómar, "
    "Santa María del Campo, Pampliega, Hontanas, Itero del Castillo, Villasilos, Lantadilla, Villasana de Mena, Valle de Tobalina, Quintana Martín "
    "Galíndez, Cillaperlata, Arija, Soncillo, Valle de Valdebezana, Mave, Olleros de Pisuerga, Brañosera, Lebanza, San Salvador de Cantamuda, Triollo, "
    "Cardaño de Arriba, Alba de Cerrato, Cevico de la Torre, Hornillos de Cerrato, Tariego de Cerrato, Villaviudas, Antigüedad, Cordovilla la Real, "
    "Hérmedes de Cerrato, Calzada de Valdunciel, Aldealengua, Villamayor, Pelabravo, Carrascal de Barregas, Monterrubio de Armuña, San Felices de los "
    "Gallegos, Hinojosa de Duero, La Fregeneda, Vilvestre, Saucelle, Aldeadávila de la Ribera, Masueco, Pereña de la Ribera, Sobradillo, Puerto Seguro, "
    "El Payo, Navasfrías, Peñaparda, Agallas, El Cabaco, Nava de Francia, Trefacio, San Martín de Castañeda, Vigo de Sanabria, Lubián, Hermisende, "
    "Porto, Pedralba de la Pradería, Muelas del Pan, Ricobayo, Villardiegua de la Ribera, Fariza, Torregamones, Moral de Sayago, Pereruela, Almeida de "
    "Sayago, Villafáfila, Tapioles, San Agustín del Pozo, Manganeses de la Lampreana, Granja de Moreruela, Santa Croya de Tera, Mózar, Peñausende, "
    "Bóveda de Toro, Villabuena del Puente, Morales de Toro, Venialbo, Fuentelapeña, Vadillo de la Guareña, El Pego",
 5: "Villabaruz de Campos, Villagarcía de Campos, Castroverde de Campos, Villarrín de Campos, Villanueva del Campillo, Becilla de Valderaduey, Cuenca "
    "de Campos, Villafrechós, Melgar de Arriba, Villacid de Campos, Barcial de la Loma, Aguilar de Campos, Gordaliza del Pino, Cabrillanes, Murias de "
    "Paredes, Riello, Soto y Amío, Las Omañas, Valdesamario, Lucillo, Truchas, Encinedo, Castrocontrigo, Quintana del Castillo, Villagatón, Brazuelo, "
    "Santiago Millas, Val de San Lorenzo, Luyego, Santa Colomba de Somoza, Rabanal del Camino, Foncebadón, Peñalba de Santiago, San Esteban de "
    "Valdueza, Priaranza del Bierzo, Borrenes, Puente de Domingo Flórez, Sobrado, Oencia, Trabadelo, Vega de Valcarce, Balboa, Barjas, Candín, "
    "Peranzanes, Páramo del Sil, Palacios del Sil, Igüeña, Noceda del Bierzo, Folgoso de la Ribera, Torre del Bierzo, Albares de la Ribera, Congosto, "
    "Cubillos del Sil, Arganza, Sancedo, Paradaseca, Barrios de Luna, Sena de Luna, Los Barrios de Luna, San Emiliano, Villamanín, Cármenes, "
    "Valdelugueros, Valdepiélago, Crémenes, Valderrueda, Prado de la Guzpeña, Cebanico, Almanza, Villazanzo de Valderaduey, Joarilla de las Matas, "
    "Gordoncillo, Castrocalbón, Destriana, Riego de la Vega, Soto de la Vega, Regueras de Arriba, Villamontán de la Valduerna, Palacios de la "
    "Valduerna, San Román de Hornija, Villalbarba, Torrecilla de la Abadesa, Castrillo-Tejeriego, Olivares de Duero, Sardón de Duero, Traspinedo, "
    "Villabáñez, Castronuevo de Esgueva, Encinas de Esgueva, Canillas de Esgueva, Villafuerte, Esguevillas de Esgueva, Villaco, Amusquillo, Piñel de "
    "Abajo, Piñel de Arriba, Bahabón, Cogeces del Monte, Fompedraza, Montemayor de Pililla, Langayo, San Miguel del Arroyo, Chañe, Fresneda de Cuéllar, "
    "Vallelado, Sanchonuño, Gomezserracín, Navalmanzano, Zarzuela del Pinar, Fuentesoto, Sacramenia, Fuentidueña, Castro de Fuentidueña, Calabazas de "
    "Fuentidueña, Valtiendas, Aldeanueva de la Serrezuela, Montejo de la Vega de la Serrezuela, Carrascal del Río, Castrojimeno, Sebúlcor, Urueñas, "
    "Castroserracín, Grajera, Boceguillas, Cerezo de Abajo, Cerezo de Arriba, Castillejo de Mesleón, Santo Tomé del Puerto, Prádena, Arcones, "
    "Matabuena, Gallegos, Collado Hermoso, Pelayos del Arroyo, Brieva, Basardilla, Espirdo, Tizneros, Valseca, Bernuy de Porreros, Hontanares de "
    "Eresma, Abades, Garcillán, Martín Miguel, Marugán, Labajos, Muñopedro, Etreros, Juarros de Voltoya",
},
"reptil": {
 1: "serpiente=serpientes=culebra, cocodrilo, lagarto, tortuga, lagartija, iguana, camaleón=camaleon, caimán, dragón de Komodo, víbora=vibora, cobra, "
    "pitón=piton, anaconda, boa, salamanquesa, gecko=geco",
 2: "aligátor=alligator=aligator, galápago, tortuga marina, tortuga boba, tortuga laúd, tortuga de tierra=tortuga terrestre, tortuga gigante=tortuga de "
    "las Galápagos, cascabel=serpiente de cascabel, cobra real, mamba=mamba negra, mamba verde, coral=serpiente coral, boa constrictor, pitón "
    "reticulada, pitón bola, víbora áspid=áspid, víbora hocicuda, culebra bastarda, culebra de escalera, culebra de agua=culebra viperina, culebra de "
    "collar, eslizón, lución, varano, monstruo de Gila, dragón barbudo=pogona, basilisco, clamidosaurio=lagarto de gorguera, gavial, cocodrilo del "
    "Nilo, cocodrilo marino, lagarto ocelado, lagarto verde, lagarto gigante de El Hierro, salamanquesa común, tuátara=tuatara, anfisbena=culebrilla "
    "ciega, taipán, crótalo, víbora del Gabón, cabeza de cobre=cabeza de lanza, dragón de agua, dragón volador, iguana marina, iguana verde, tortuga de "
    "Florida, tortuga mora, tortuga mediterránea, tortuga verde, tortuga carey=carey, tortuga caimán, tortuga mordedora, tortuga de orejas rojas",
 3: "cocodrilo americano, cocodrilo de Cuba, cocodrilo enano, caimán de anteojos=yacaré, yacaré, caimán negro, falso gavial, gavial del Ganges, "
    "aligátor chino, cocodrilo de Morelet, cocodrilo del Orinoco, galápago leproso, galápago europeo, tortuga estrellada, tortuga de espolones, tortuga "
    "leopardo, tortuga rusa, tortuga griega, tortuga de caja, tortuga matamata=matamata, tortuga de cuello de serpiente, tortuga lora, tortuga golfina, "
    "tortuga plana, tortuga de Aldabra, tortuga del desierto, tortuga pintada, tortuga almizclera, tortuga blanda, tortuga de nariz de cerdo, geco "
    "leopardo, geco tokay=tokay, geco crestado, geco diurno, salamanquesa rosada, eslizón tridáctilo, eslizón de lengua azul, lagartija colilarga, "
    "lagartija ibérica, lagartija de Bocage, lagartija ibicenca, lagartija balear, lagartija roquera, lagartija colirroja, lagarto canario, lagarto "
    "tizón, lagarto de Gran Canaria, lagarto atigrado, lagarto armadillo, lagarto cornudo=camaleón cornudo, moloch=diablo espinoso, eslizón gigante, "
    "varano del Nilo, varano acuático, varano de la sabana, varano arborícola, iguana rinoceronte, iguana del desierto, iguana de cola "
    "espinosa=garrobo, chuckwalla, anolis, abaniquillo, jesucristo=lagarto Jesucristo, camaleón común, camaleón pantera, camaleón velado=camaleón del "
    "Yemen, camaleón de Jackson, culebra de herradura, culebra lisa, culebra lisa europea, culebra lisa meridional, culebra de cogulla, culebra rayada, "
    "culebra del maíz=serpiente del maíz, serpiente rey, serpiente lechera, serpiente de jardín, serpiente ratonera, serpiente nariz de cerdo, "
    "serpiente arborícola, serpiente marina, serpiente de mar, serpiente látigo, serpiente tigre, serpiente voladora, serpiente de ojos de gato, "
    "serpiente ciega, víbora de Lataste, víbora cornuda, víbora de cuernos, víbora del desierto, víbora bufadora, víbora de Russell, víbora europea, "
    "víbora de pestañas, víbora de foseta, víbora rinoceronte, cobra escupidora, cobra egipcia, cobra de anteojos, krait, búngaro, mamba de Jameson, "
    "boomslang, taipán del interior, serpiente marrón, serpiente parda oriental, serpiente tigre australiana, cascabel diamante, cascabel cornuda, "
    "mocasín, mocasín de agua, cantil, nauyaca=terciopelo, bushmaster=surucucú, jararaca, boa arcoíris, boa esmeralda, boa arborícola, boa de arena, "
    "anaconda verde, anaconda amarilla, pitón birmana, pitón de roca, pitón de la India, pitón verde, pitón alfombra, pitón real",
 4: "dinosaurio=dinosaurios, dragón de agua chino, dragón de agua australiano, dragón de bosque, agama, agama común, agama de colores, uromastyx=lagarto de cola espinosa, "
    "lagarto de collar, lagarto de cristal, lagarto de lava, lagarto cocodrilo, lagarto caimán, lagarto de Gila, lagarto moteado mexicano, heloderma, "
    "tegu, tegu argentino, ameiva, cordylus, lagarto perentie, tiliqua, eslizón de cola de prensil, eslizón de cinco líneas, culebrilla, anfisbena "
    "ibérica, culebrilla ciega, pigopódido, lagarto sin patas, salamanquesa de muros, gecko de Madagascar, gecko de cola de hoja, gecko satánico de "
    "cola de hoja, gecko volador, gecko de dedos de hoja, camaleón de Parson, camaleón enano, brookesia, camaleón de las Seychelles, camaleón africano, "
    "rincocéfalo, tortuga de las Seychelles, tortuga radiada, tortuga de Hermann, tortuga de Kleinmann, tortuga araña, tortuga de Bell, tortuga "
    "carbonaria, tortuga de patas rojas, tortuga de patas amarillas, tortuga gopher, tortuga de pantano, tortuga de Kemp, tortuga oliva, galápago de "
    "Florida, galápago de orejas amarillas, tortuga de vientre rojo, tortuga de río, tortuga de cuello lateral",
 5: "lagarto de Bocage, lagarto verdinegro, lagarto pirenaico, lagartija serrana, lagartija pirenaica, lagartija carpetana, lagartija de Valverde, "
    "lagartija cenicienta, lagartija de Carbonell, lagartija de Guadarrama, lagartija aranesa, lagarto de La Gomera, lagarto gigante de La Gomera, "
    "lagarto de Tenerife, lagarto moteado canario, perenquén, perenquén de Delalande, eslizón canario, lisa, lisneja, salamanquesa de Tenerife, culebra "
    "viperina, culebra de Esculapio, culebra de Montpellier, víbora seoane, víbora de Seoane, víbora aspid, víbora de Orsini, culebrilla de cristal",
},
"en_aeropuerto": {
 1: "avión=aviones, pista=pista de aterrizaje, maleta=maletas, equipaje, control de seguridad=seguridad=control, pasaporte, billete=billete de avión, "
    "tarjeta de embarque, puerta de embarque=puerta, terminal, piloto, azafata=azafatas=auxiliar de vuelo=tripulante de cabina, facturación=mostrador "
    "de facturación=facturar, cinta de equipaje=cinta=cinta transportadora, duty free=tienda libre de impuestos, torre de control, pasajeros=pasajero, "
    "aduana",
 2: "mostrador=mostradores, pantallas=pantalla de salidas=panel de salidas=paneles, salidas, llegadas, embarque, sala de embarque, retrasos=retraso, cancelaciones, tiendas, "
    "restaurantes, cafetería, bar, baños=aseos=servicios, policía, guardia civil, guardias, controlador aéreo=controladores, escáner=escáner de rayos "
    "X=rayos X, arco de seguridad=detector de metales, bandejas, carrito=carritos=carrito de maletas, cinta mecánica=pasillo rodante, escaleras "
    "mecánicas, ascensor, finger=pasarela, autobús=bus, lanzadera, parking=aparcamiento, taxis=taxi, metro, tren, alquiler de coches=rent a car, "
    "oficina de cambio=cambio de moneda=casa de cambio, cajero=cajero automático, información=punto de información, objetos perdidos, sala VIP=VIP "
    "lounge=lounge, hangar, helicóptero, avioneta, jet privado, megafonía=anuncios por megafonía, reloj, plastificar maletas=plastificadora, bolsa de "
    "plástico, líquidos=bote de 100 ml, perros policía=perros, sillas=asientos, enchufes, wifi, colas=cola, Burger King, McDonald's, Starbucks, Relay, "
    "Hudson, Mango, farmacia, fast track, control de pasaportes=control de fronteras=fronteras, visado, comandante, copiloto, mecánicos, personal de "
    "tierra, maleteros, vehículos de pista, escalera=escalerilla, combustible=queroseno, camión cisterna, viento=manga de viento=manga, luces de pista, "
    "radar, Iberia, Ryanair, Vueling, Easyjet, Air Europa, Barajas=Madrid-Barajas, El Prat",
 3: "pasarela de embarque, jardinera, tractor de arrastre=remolcador=pushback, follow me=coche follow me, carro de equipaje, cinta de carga, "
    "plataforma=apron, calle de rodaje, umbral, ILS, VOR, balizas, PAPI, cono de viento, estación meteorológica, bomberos=parque de bomberos, camión de "
    "bomberos, ambulancia, enfermería, capilla=sala de oración, sala de lactancia, zona infantil, zona de fumadores, consigna, taquillas, guardarropa, "
    "peluquería, spa, hotel, cápsulas para dormir, gimnasio, slots, operadores, handling, Aena, Aena SME, servicio de asistencia=PMR=asistencia PMR, "
    "silla de ruedas, carrito de golf, báscula=balanza, medidor de equipaje, equipaje de mano, mochila, maleta de cabina, equipaje especial, equipaje "
    "sobredimensionado, maletas perdidas=equipaje perdido=reclamación de equipaje, hoja de reclamaciones, cinta de reclamación, mostrador de la "
    "aerolínea, self check-in=check-in=quiosco de facturación=autofacturación, quiosco, kiosco, prensa, revistas, libros, peluches, souvenirs, "
    "perfumes, tabaco, alcohol, chocolate, Toblerone, gafas de sol, auriculares, almohada de viaje=cojín de viaje, adaptador, cargador, agua, botella "
    "de agua, fuente de agua, máquina de vending=máquina expendedora, cafés, bocadillos, sándwiches, zona de recogida=Kiss and Fly=kiss and ride, "
    "abrazos, despedidas, carteles con nombres=cartel, chófer, conductor de VTC=Uber=Cabify, turistas, ejecutivos, mochileros, influencers, pasaporte "
    "electrónico=puertas automáticas, eGates, ABC, policía nacional, guardia civil de fronteras, agentes de aduanas, cacheo, perro antidroga, perro "
    "detector, rayos X de equipaje, body scanner=escáner corporal, guantes, sanitizante, vuelos, horarios, conexiones=escala=escalas, tránsito, "
    "transbordo, vuelo nacional, vuelo internacional, vuelo low cost, terminal satélite, satélite, tren interterminal, puente aéreo, Schengen, no "
    "Schengen",
 4: "radar meteorológico, SMR, NOTAM, ATIS, centro de control de área, frecuencias, transpondedor, código squawk, luces de aproximación, luces de "
    "borde, luces de eje, marcas de pista, número de pista, cabecera, rodadura, hangar de mantenimiento, talleres, motores, APU, GPU=planta eléctrica, "
    "aire acondicionado de tierra, toma de combustible, hidrante, deshielo=descongelador=antihielo, glicol, quitanieves, barredora, aves=pájaros, "
    "halcones=cetrería, halconero, espantapájaros, cañones de gas, catering, camión de catering, camión de aguas residuales, camión de agua potable, "
    "cargo=terminal de carga, carga aérea, contenedores ULD, palets, mercancías, correo, paquetería, DHL, FedEx, UPS, museo aeronáutico, "
    "mirador=terraza de spotters, spotters, aviones de época, avión presidencial, Falcon, detector de explosivos, swab=hisopo, tarjeta de acceso, "
    "acreditaciones, chalecos reflectantes, orejeras=protectores auditivos, señaleros=señalero, raquetas de señalización, calzos, conos, barreras, "
    "vallas, garitas, controles de acceso",
 5: "aerostación, aeródromo, helipuerto, pista de vuelo, zona de seguridad de extremo de pista=RESA, pista de pruebas de motores, zona de espera, punto "
    "de espera, apartaderos, plataforma de deshielo, zona de cuarentena, sanidad exterior, PIF, PCF, puesto de inspección fronteriza, fitosanitario, "
    "centro de internamiento, sala de inadmitidos, sala de asilo, ventanilla de devolución de IVA=tax free=devolución del IVA, DIVA, global blue, "
    "flota, matrícula, librea, alerón, tren de aterrizaje, reactores, turbinas, cabina, bodega, galley, sobrecargo, catering a bordo",
},
})

MANO.update({
"forma_fiesta": {
 1: "juerga, fiestón=fiestón padre, farra, parranda, marcha, botellón=botellona=botelleo, fiesta, guateque, sarao, jarana, cachondeo, "
    "party=parti, rave, fiestuqui=fiestuki",
 2: "jolgorio, verbena, juerguecita=juerguita, desmadre, desfase, jaleo, movida, pachanga, rumba, after=afterhours=after hours, tardeo, "
    "previa=pre=preparty=prefiesta, cumple=cumpleaños, bailoteo, bailongo, baile, discoteca=disco=dis, discotequeo, farreo, "
    "francachela, bacanal, orgía, cuchipanda, comilona, cena de empresa=cena de Navidad, despedida=despedida de soltero=despedida de "
    "soltera, celebración, festejo, festival, feria, romería, fiesta mayor, fiestas del pueblo=fiesta de pueblo, verbena popular, kermés=kermesse, gala, "
    "convite, banquete, ágape, cóctel=cocktail, vermú=vermut, picoteo, merendola, chocolatada, sardinada, barbacoa=barbacoa con amigos, "
    "chuletada, paellada, calçotada, macrofiesta, fiesta temática, fiesta de disfraces, fiesta de pijamas, fiesta sorpresa, fiesta de "
    "espuma, fiesta de la espuma, noche de fiesta, salir de fiesta, salir, salir de marcha, irse de juerga, irse de farra, de parranda, "
    "darlo todo, liarla=liarse, lío, lío padre, fiesta loca, fiesta universitaria, cachondeo padre",
 3: "jarana gorda, holgorio, bullanga, bulla, bureo, tiberio, zambra, zarabanda, juerga flamenca, juerga de las buenas, "
    "chundachunda=chunda chunda, fiestorro, fiestorra, fiestichola, festichola, pachangueo, perreo, perreíto, reggaetoneo, "
    "juerguecilla, farrita, fiestecita, fiestilla, guatequito, discomóvil=disco móvil, charanga, peña=peñas, fiesta de peñas, "
    "chupinazo, cohetada, mascletà, cremà, sanjuanada=noche de San Juan, nochevieja, cotillón, fin de fiesta, garden party, pool party, "
    "beach party, house party, fiesta en casa, quedada, kedada, inauguración, housewarming, baby shower, gender reveal, bautizo, "
    "comunión, boda, puesta de largo, baile de graduación=graduación=prom, baile de fin de curso, cena de fin de curso, carnaval, "
    "carnavales, entroido, bajada, cabalgata, procesión, fallas, Sanfermines, tomatina, Feria de Abril, fiesta rave, free party, "
    "macrobotellón, sesión, sesión vermú, matinal, desparrame, despiporre, desmelene, desenfreno, desmadre total, cachondeo general, "
    "gozadera",
 4: "jolgorio padre, juerga padre, trapisonda, trápala, jarandina, guateque yeyé, farándula, festolina, chirigota, cachupinada, "
    "comistraje, banquetazo, fiestorrón, botellódromo, fiesta de la cerveza=Oktoberfest, fiesta de la vendimia, fiesta de la "
    "matanza=matanza, fiesta de quintos=quintos, verbena de la Paloma, fiesta en el campo, sanmiguelada, romería rociera, rocío=El "
    "Rocío, zambomba, belén viviente, villancicos, aguinaldo, fandango, jam session, fiesta privada, fiesta blanca, fiesta "
    "ibicenca=fiesta ad lib=ad lib, fiesta flower power, fiesta hawaiana, fiesta de los 80",
 5: "jácara, zahora, zambra gitana, sarao palaciego, festín, bacanales, saturnales, lupercales, juegos florales, carnestolendas, "
    "mojiganga, mascarada, baile de máscaras, jira=gira campestre=merienda campestre, pícnic=picnic, convivencia, quedada de clase, "
    "cena de quintos, fiesta patronal, función, verbena de San Antonio, verbena de San Juan, verbena de San Pedro, encierro, capea, "
    "vaquillas, fiesta de guardar, festividad, solemnidad, conmemoración, aniversario, jubileo, joda, rumbón, parrandón, bonche, "
    "rumbita, carrete",
},
"tiene_agujas": {
 1: "reloj=relojes, brújula=brujula, pino=pinos, cactus, jeringuilla=jeringa=jeringuillas, erizo, puercoespín=puerco espín, máquina de "
    "coser, acerico, costurero, tocadiscos, abeto",
 2: "reloj de pared, reloj de cuco, reloj analógico, reloj de pulsera, despertador, cronómetro, manómetro, barómetro, velocímetro, "
    "cuentakilómetros, cuentarrevoluciones=tacómetro, termómetro, báscula, peso, balanza, gramófono, vinilo, árbol de Navidad, cedro, "
    "ciprés, alerce, pinsapo, tejo, enebro, sabina, conífera=coníferas, pinar, acupuntura, máquina de tatuar=tatuaje=tatuador, vacuna, "
    "inyección, gotero, vía, enfermera=enfermero, hospital, agujas de tejer=punto=tejer, ganchillo, bordado, costurera=costura, sastre, "
    "modista, alfiletero, kit de costura, chumbera, nopal, pez globo, erizo de mar, equidna, muñeco vudú=vudú, insulina=boli de "
    "insulina, piercing, estudio de tatuajes, catedral, campanario, torre de reloj, salpicadero, cuadro de mandos, coche, avión, cabina "
    "de avión, vía de tren=vía férrea=vías del tren, estación de tren, ferrocarril, tren",
 3: "reloj de Puerta del Sol, Big Ben, reloj de ajedrez, reloj de bolsillo, metrónomo, sismógrafo, polígrafo, electrocardiógrafo, "
    "amperímetro, voltímetro, galvanómetro, higrómetro, altímetro, indicador de gasolina=indicador de combustible, panel de mandos, "
    "medidor de presión, tensiómetro, olla exprés, olla a presión, giradiscos, plato del tocadiscos, aguja del tocadiscos, cambio de "
    "agujas, desvío, guardagujas, pinocha, pino piñonero, pino silvestre, pino carrasco, abeto rojo, araucaria, secuoya, puercoespín de "
    "dibujos, Sonic, pez erizo, pez aguja, alfiler, alfileres, imperdible, chincheta, dardo, telar, tricotosa, máquina de bordar, "
    "remalladora=overlock, máquina de coser industrial, aguja hipodérmica, catéter, cánula, análisis de sangre=extracción de sangre, "
    "donación de sangre, banco de sangre, biopsia, epidural, anestesia, punción lumbar, mesoterapia, bótox=botox, relleno de labios, "
    "ácido hialurónico, microblading, higo chumbo, saguaro, compás, centro de salud, ambulatorio, consulta del dentista=dentista, "
    "veterinario, farmacia, jardín de cactus, invernadero, vivero",
 4: "esfigmomanómetro, anemómetro, caudalímetro, dinamómetro, aguja de marear, rosa de los vientos, sextante, cuentarrevoluciones de "
    "moto, tablero de instrumentos, aguja de Cleopatra, obelisco, Space Needle, aguja gótica, pináculo, chapitel, Montserrat, aguja de "
    "mechar, aguja de colchonero, aguja de lana, aguja de crochet, aguja circular, lanzadera, rueca, huso, dedal, pez espada, marlín, "
    "agujón, pez aguja azul, Pinhead, la Bella Durmiente=Aurora, dermapen, microneedling, electrólisis, depilación eléctrica, tatuaje "
    "de henna, micropigmentación, jeringa de insulina, bolígrafo de insulina, pluma de insulina, autoinyector, EpiPen, tenrec, ratón "
    "espinoso, erizo africano, erizo pigmeo, puercoespín crestado, coendú",
 5: "galvanómetro de aguja, oscilógrafo, barógrafo, termógrafo, aguja magnética, declinatorio, teodolito, acícula=acículas, pinaza, "
    "pino de Douglas=abeto de Douglas, picea, cedro del Líbano, pino laricio, pino negro, pino canario, Aiguille du Midi, Agujas de "
    "Chamonix, Agujas de Ansabère, aguja de Veress, aguja de Tuohy, trocar, lanceta, palomita=mariposa, aguja de biopsia",
},
"cancion_coldplay": {
 1: "Viva la Vida, Yellow, The Scientist, Fix You, Clocks, Paradise, A Sky Full of Stars, Hymn for the Weekend, Something Just Like "
    "This, My Universe, Adventure of a Lifetime, Higher Power",
 2: "Speed of Sound, Trouble, In My Place, Shiver, Talk, Every Teardrop Is a Waterfall=Every Teardrop, Princess of China, Magic, Orphans, Up&Up=Up and "
    "Up, Violet Hill, Lovers in Japan, Lost=Lost!, Charlie Brown, Christmas Lights, Feels Like I'm Falling in "
    "Love=feelslikeimfallinginlove, We Pray, Daddy, Life in Technicolor, Strawberry Swing, Midnight, Ink, True Love, Atlas, Don't "
    "Panic, Sparks, Politik, God Put a Smile upon Your Face, Warning Sign, Amsterdam, Green Eyes, Daylight, The Hardest Part, Swallowed "
    "in the Sea, What If, White Shadows, X&Y=X and Y, Square One, Fun, Everglow, Birds, Army of One, Up in Flames, Us Against the "
    "World, Hurts Like Heaven, Champion of the World, Biutyful, Coloratura, Let Somebody Go, Humankind, Infinity Sign, Music of the "
    "Spheres, All My Love, Good Feelings, Jupiter, Aeterna, A Head Full of Dreams, Amazing Day, Kaleidoscope, Miracles, Hypnotised",
 3: "Spies, Parachutes, High Speed, Everything's Not Lost, Help Is Round the Corner, We Never Change, Brothers & Sisters=Brothers and "
    "Sisters, Only Superstition, A Rush of Blood to the Head, A Whisper, Twisted Logic, A Message, Low, Til Kingdom Come=Kingdom Come, "
    "Gravity, How You See the World, Cemeteries of London, Reign of Love, Yes, Death and All His Friends, 42, Glass of Water, Mylo "
    "Xyloto, Major Minus, U.F.O.=UFO, Up with the Birds, M.M.I.X.=MMIX, A Hopeful Transmission, Don't Let It Break Your Heart, Always "
    "in My Head, Ghost Story, Another's Arms, Oceans, O, Colour Spectrum, Sunrise, Church, Arabesque, Guns, Trouble in Town, Cry Cry "
    "Cry, Èkó=Eko, Old Friends, BrokEn=Broken, People of the Pride, Human Heart, One World, iAAM, Moon Music, Life Is for Living, Rainy "
    "Day, Postcards from Far Away, Prospekt's March, Poppyfields, Moses, When I Need a Friend, All I Can Think About Is You, Aliens=A L "
    "I E N S, E-Lo, Flags, Bigger Stronger, Easy to Please, Ode to Deodorant",
 4: "No More Keeping My Feet on the Ground, Such a Rush, Careful Where You Stand, For You, Crests of Waves, Animals, Pour Me, See You "
    "Soon, Things I Don't Understand, How You See the World No. 2, Proof, The World Turned Upside Down, Lhuna, Now My Feet Won't Touch "
    "the Ground, Miracles (Someone Special)=Miracles Someone Special, I Bloom Blaum, 1.36, Murder, Moving to Mars, Lost+=Lost Plus, "
    "Life in Technicolor ii=Life in Technicolor 2, The Goldrush, Safety",
 5: "Everyday Life, Viva la Vida or Death and All His Friends, Bani Adam, WOTW/POTP=WOTW POTP",
},
"personaje_stranger": {
 1: "Once=Eleven=011=El=Jane=Jane Hopper=Jane Ives, Mike=Mike Wheeler, Dustin=Dustin Henderson, Lucas=Lucas Sinclair, Will=Will Byers, "
    "Max=Max Mayfield, Steve=Steve Harrington, Hopper=Jim Hopper=Jefe Hopper=Jim, Joyce=Joyce Byers, Nancy=Nancy Wheeler, "
    "Jonathan=Jonathan Byers, Vecna=Henry Creel=Henry=Uno=One=001, Demogorgon=Demogorgón=Demogorgo",
 2: "Eddie=Eddie Munson, Robin=Robin Buckley, Billy=Billy Hargrove, Erica=Erica Sinclair, Barb=Barbara Holland=Barbara, Murray=Murray "
    "Bauman, Bob=Bob Newby, Brenner=Doctor Brenner=Dr. Brenner=Martin Brenner=Papá, Owens=Doctor Owens=Dr. Owens=Sam Owens, "
    "Kali=Ocho=Eight=008, Argyle, Suzie=Susie, Ted=Ted Wheeler, Karen=Karen Wheeler, Holly=Holly Wheeler, Azotamentes=Mind "
    "Flayer=Desuellamentes=Desollador de mentes=Flagelador mental, Demoperro=Demoperros=Demodog=Demodogs, Chrissy=Chrissy Cunningham, "
    "Jason=Jason Carver, Benny=Benny Hammond, Alexei, Enzo=Dmitri=Dmitri Antonov, Yuri, Carol, Tommy=Tommy H, Heather=Heather Holloway, "
    "Clarke=señor Clarke=profesor Clarke=Scott Clarke, Lonnie=Lonnie Byers, Neil=Neil Hargrove, Dart, Mews, "
    "Demobat=Demobats=Demomurciélagos, Kline=alcalde Kline=Larry Kline",
 3: "Dos=Two=002, Becky=Becky Ives, Terry=Terry Ives, Angela, Fred=Fred Benson, Patrick=Patrick McKinney, Wayne=Wayne Munson, "
    "Sullivan=coronel Sullivan=Jack Sullivan, Victor Creel=Victor, Grigori, Ozerov, Bruce=Bruce Lowe, Tom Holloway, Janet Holloway, "
    "Doris Driscoll=señora Driscoll, Troy, James, Gareth, Jeff, Claudia Henderson=Claudia=señora Henderson, Susan Hargrove=Susan, "
    "Hellfire=Club Hellfire=Hellfire Club, Diez=Ten=010",
 4: "Connie Frazier=Frazier=agente Frazier, Shepard, Callahan=agente Callahan, Powell=agente Powell, Florence, Donald Melvald=Melvald, "
    "Virginia Creel, Alice Creel, Sue Sinclair, Charles Sinclair, Funshine, Mick, Axel, Dottie, Andy, Dr. Kay=Kay=doctora Kay, "
    "Akers=teniente Akers, Derek=Derek Turnbow, Lenora Hopper=Lenora, Sara Hopper=Sara=Sarah",
 5: "Dr. Hatch=Hatch, Vickie, Tina, Keith",
},
"ciudad_clm": {
 1: "Toledo, Cuenca, Albacete, Ciudad Real, Guadalajara, Talavera de la Reina=Talavera, Puertollano, Almagro, Consuegra, Tomelloso, "
    "Valdepeñas, Alcázar de San Juan=Alcazar de San Juan, Sigüenza, Hellín",
 2: "Villarrobledo, Almansa, Azuqueca de Henares=Azuqueca, Illescas, Seseña, Manzanares, Daimiel, La Roda, Tarancón, Quintanar de la "
    "Orden, Madridejos, Mora, Sonseca, Torrijos, Oropesa, Campo de Criptana, Socuéllamos, Herencia, Pedro Muñoz, La Solana, Villanueva "
    "de los Infantes, Almadén, Miguelturra, Argamasilla de Alba, El Toboso, Belmonte, San Clemente, Motilla del Palancar, Las "
    "Pedroñeras, Mota del Cuervo, Caudete, Tobarra, Ocaña, Esquivias, Bargas, Fuensalida, Escalona, Lagartera, Los Yébenes, Villacañas, "
    "Cabanillas del Campo, Marchamalo, El Casar, Alovera, Pastrana, Brihuega, Molina de Aragón, Atienza, Sacedón, Chinchilla de "
    "Monte-Aragón=Chinchilla, Alcaraz, Riópar, Valdeganga, Membrilla, Malagón, Almodóvar del Campo, Bolaños de Calatrava, Quero, Yepes, "
    "Orgaz, Olías del Rey, Nambroca, Mocejón, Añover de Tajo, Méntrida, Yuncos, Yeles, Ugena, Numancia de la Sagra, Huete, Priego, "
    "Villanueva de la Jara, Iniesta, Quintanar del Rey, Cifuentes, Jadraque, Mondéjar, Horche, Trillo, Tembleque, Corral de Almaguer, "
    "Lillo, Puebla de Montalbán=La Puebla de Montalbán, El Puente del Arzobispo=Puente del Arzobispo, Navahermosa",
 3: "Argamasilla de Calatrava, Moral de Calatrava, Calzada de Calatrava, Aldea del Rey, Granátula de Calatrava, Valenzuela de "
    "Calatrava, Carrión de Calatrava, Torralba de Calatrava, Pozuelo de Calatrava, Ballesteros de Calatrava, Cañada de Calatrava, "
    "Corral de Calatrava, Fuente el Fresno, Villarrubia de los Ojos, Villarta de San Juan, Arenas de San Juan, Puerto Lápice, Santa "
    "Cruz de Mudela, Viso del Marqués=El Viso del Marqués, Torrenueva, Castellar de Santiago, Villamanrique, Torre de Juan Abad, "
    "Villahermosa, Alhambra, Carrizosa, Ruidera, Ossa de Montiel, Montiel, Fuenllana, Cózar, Terrinches, Albaladejo, Almedina, Puebla "
    "del Príncipe, Abenójar, Almadenejos, Chillón, Saceruela, Agudo, Piedrabuena, Porzuna, Fernán Caballero, Picón, Alcolea de "
    "Calatrava, Luciana, Horcajo de los Montes, Retuerta del Bullaque, El Robledo, Brazatortas, Mestanza, Hinojosas de Calatrava, "
    "Solana del Pino, Fuencaliente, Elche de la Sierra, Ayna, Letur, Yeste, Nerpio, Molinicos, Liétor, Socovos, Férez, Ontur, Albatana, "
    "Fuente-Álamo, Montealegre del Castillo, Madrigueras, Tarazona de la Mancha, Casas-Ibáñez, Mahora, Alcalá del Júcar, Jorquera, "
    "Alpera, Bonete, Higueruela, Pozo Cañada, El Bonillo, Munera, Lezuza, Balazote, Barrax, Fuensanta, Minaya, Villalgordo del Júcar, "
    "La Gineta, Tinajeros, Villamalea, Fuentealbilla, Abengibre, Cenizate, Golosalvo, Navas de Jorquera, Motilleja, Hoya-Gonzalo, "
    "Corral-Rubio, Gerindote, Novés, Maqueda, Santa Olalla, Almorox, Cadalso, Hormigos, Camarena, Casarrubios del Monte, Valmojado, Las "
    "Ventas de Retamosa, Recas, Yunclillos, Cedillo del Condado, Pantoja, Alameda de la Sagra, Cobeja, Villaluenga de la Sagra, Magán, "
    "Villaseca de la Sagra, Burguillos de Toledo, Cobisa, Argés, Layos, Ajofrín, Almonacid de Toledo, Mascaraque, Villaminaya, "
    "Mazarambroz, Polán, Gálvez, Menasalbas, San Pablo de los Montes, Los Navalmorales, Los Navalucillos, Belvís de la Jara, Sevilleja "
    "de la Jara, Calera y Chozas, Velada, Navalcán, El Real de San Vicente, La Iglesuela, Almendral de la Cañada, Cebolla, Malpica de "
    "Tajo, Carpio de Tajo=El Carpio de Tajo, Mesegar de Tajo, Villarejo de Montalbán, Noez, Totanés, Pulgar, Villanueva de Alcardete, "
    "Villamuelas, Villasequilla, Huerta de Valdecarábanos, Dosbarrios, Noblejas, Villarrubia de Santiago, Santa Cruz de la Zarza, "
    "Cabezamesada, El Romeral, La Guardia, Miguel Esteban, Villafranca de los Caballeros, Camuñas, Urda, Villamayor de Santiago, "
    "Horcajo de Santiago, Pozorrubio de Santiago, Uclés, Saelices, Villarejo de Fuentes, Carrascosa del Campo, Cañete, Beteta, "
    "Tragacete, Uña, Valdemeca, Villalba de la Sierra, Las Majadas, Mariana, Landete, Moya, Salvacañete, Cardenete, Almodóvar del "
    "Pinar, Minglanilla, Campillo de Altobuey, Buenache de Alarcón, Alarcón, El Provencio, Sisante, Casasimarro, Tébar, Honrubia, "
    "Castillo de Garcimuñoz, Santa María del Campo Rus, Villaescusa de Haro, Torrubia del Campo, Huelves, Barajas de Melo, Leganiel, "
    "Almonacid de Zorita, Zorita de los Canes, Albalate de Zorita, Chiloeches, Torija, Valdeavellano, Yunquera de Henares, Fontanar, "
    "Humanes, Mohernando, Tamajón, Valverde de los Arroyos, Majaelrayo, Campillo de Ranas, Hiendelaencina, Galve de Sorbe, Cogolludo, "
    "Villanueva de la Torre, Quer, Torrejón del Rey, Uceda, El Cubillo de Uceda, Pioz, Pozo de Guadalajara, Yebes, Valdeluz, Loranca de "
    "Tajuña, Fuentelencina, Budia, Durón, Auñón, Alocén, Peñalver, Romanones, Tendilla, Lupiana, Aranzueque, Armuña de Tajuña, Hita, "
    "Torre del Burgo, Matarrubia, Medinaceli, Alcolea del Pinar, Maranchón, Mazarete, Checa, Orea, Peralejos de las Truchas, Zaorejas, "
    "Taravilla, Villel de Mesa, Milmarcos, Embid, Tartanedo, Anquela del Ducado, Luzón, Ciruelos del Pinar",
 4: "Valverde de Júcar, Belmontejo, Castillejo de Iniesta, Ledaña, Graja de Iniesta, Villagarcía del Llano, El Peral, Valhermoso de la "
    "Fuente, Olivares de Júcar, Atalaya del Cañavate, Cervera del Llano, La Almarcha, Hontanaya, El Pedernoso, Las Mesas, San Lorenzo "
    "de la Parrilla, Montalbo, Puebla de Almenara, Villar de Cañas, Zafra de Záncara, Fuente de Pedro Naharro, Tribaldos, Rozalén del "
    "Monte, Paredes, Vellisca, Saceda-Trasierra, Valdeolivas, Albalate de las Nogueras, Cañaveras, Villaconejos de Trabaque, Arcas, "
    "Villar de Olalla, Fuentes, Chillarón de Cuenca, Sotos, Villalba del Rey, Buendía, Alcocer, Pareja, Escamilla, Valdeconcha, "
    "Chillarón del Rey, El Olivar, Millana, Salmerón, Alique, Almonacid del Marquesado, Hinojosa de San Vicente, Navamorcuende, Sotillo "
    "de las Palomas, Marrupe, Nuño Gómez, Montesclaros, Mejorada, Segurilla, Cervera de los Montes, Pepino, Lucillos, Montearagón, "
    "Cazalegas, Alcabón, Torrico, Valdeverdeja, Azután, Alcolea de Tajo, Aldeanueva de Barbarroya, La Nava de Ricomalillo, Puerto de "
    "San Vicente, Aldeanueva de San Bartolomé, Mohedas de la Jara, Retamoso de la Jara, Espinoso del Rey, Robledo del Mazo, Hontanar, "
    "Navalmoralejo, Los Cerralbos, La Pueblanueva, Erustes, Carriches, Domingo Pérez, Otero, Santo Domingo-Caudilla, Escalonilla, "
    "Burujón, Albarreal de Tajo, Rielves, Barcience, Huecas, Portillo de Toledo, Villamiel de Toledo, Arcicóllar, Camarenilla, Chozas "
    "de Canales, Lominchar, Palomeque, El Viso de San Juan, Carranque, Cabañas de la Sagra, Borox, Torralba de Oropesa, Alcañizo, "
    "Caleruela, Herreruela de Oropesa, La Calzada de Oropesa, Arroba de los Montes, Navalpino, Puebla de Don Rodrigo, Alcoba, "
    "Valdemanco del Esteras, Las Labores, Llanos del Caudillo, Villanueva de San Carlos, Cabezarados, Cabezarrubias del Puerto, "
    "Villamayor de Calatrava, Anchuras, Navas de Estena, Alamillo, Guadalmez, Villanueva de la Fuente, Peñas de San Pedro, Pozohondo, "
    "Casas de Juan Núñez, Alatoz, Carcelén, Villa de Ves, Casas de Ves, Balsa de Ves, Villatoya, La Recueja, Cotillas, Bogarra, Paterna "
    "del Madera, Vianos, Salobre, Villapalacios, Bienservida, Villaverde de Guadalimar, Masegoso, Peñascosa, Robledo, Viveros, El "
    "Ballestero, Povedilla, Alcadozo, San Pedro, Casas de Lázaro, Pétrola, Montalvos, La Herrera",
 5: "Valdesotos, Retiendas, Puebla de Valles, Palazuelos, Carabias, Imón, Rienda, Santamera, Bustares, La Huerce, El Ordial, Umbralejo, "
    "La Vereda, Robleluengo, Campillejo, Condemios de Arriba, Condemios de Abajo, Albendiego, Somolinos, Prádena de Atienza, Villares "
    "de Jadraque, Alcorlo, Congostrina, Membrillera, Huérmeces del Cerro, Riba de Saelices, Ablanque, Huertahernando, Canales de "
    "Molina, Megina, Terzaguilla, Valsalobre, Poveda de la Sierra, Huélamo, Vega del Codorno, Masegosa, Lagunaseca, Santa María del "
    "Val, Cueva del Hierro, Castejón, Puente de Vadillos, Fresneda de la Sierra, Portilla, Zarzuela, Sotorribas, Ribagorda, Torralba, "
    "Albendea, Arandilla del Arroyo, Alcohujate, Castillo-Albaráñez, Cañamares, Cañizares, Carrascosa, Fuertescusa, Poyatos, "
    "Valdemoro-Sierra, Tejadillos, Zafrilla, Boniches, Pajaroncillo, Cañada del Hoyo, Campillos-Paravientos, Algarra, Aliaguilla, "
    "Garaballa, Talayuelas, Mira, Enguídanos, Paracuellos, Monteagudo de las Salinas, Narboneta, Henarejos, Yémeda",
},
"animal_sabana": {
 1: "león=leones=leona, cebra=cebras, jirafa=jirafas, elefante=elefantes=elefante africano, ñu=ñus, hiena=hienas, guepardo=guepardos, "
    "rinoceronte=rinocerontes, hipopótamo=hipopotamo=hipopótamos, leopardo=leopardos, búfalo=búfalos=búfalo africano, gacela=gacelas, "
    "avestruz=avestruces, suricato=suricata=suricatos, jabalí verrugoso=facóquero=Pumba",
 2: "impala, antílope=antílopes, chacal, buitre=buitres, cocodrilo=cocodrilo del Nilo, babuino=babuinos, mono, chimpancé, licaón=perro "
    "salvaje africano, mangosta, marabú, flamenco, termita=termitas, hormiga, escarabajo pelotero, serpiente, mamba negra=mamba, cobra, "
    "pitón, águila, águila marcial, halcón, serval, caracal, gacela de Thomson, gacela de Grant, kudú=kudu, órice=órix=oryx, "
    "eland=eland común, topi, dik-dik, springbok, cálao, pájaro secretario=secretario, garza, cigüeña, pelícano, grulla coronada, "
    "jabalí, puercoespín, oso hormiguero=cerdo hormiguero=oricteropo, lagarto, tortuga, rata topo, liebre, insectos, mosca tse-tse, "
    "mosquito, langosta, saltamontes, escorpión, araña, mariposa, rinoceronte blanco, rinoceronte negro, elefante de sabana",
 3: "ñu azul, cebra de Grevy, cebra de llanura, jirafa reticulada, jirafa masai, antílope sable, antílope ruano, cobo=cobo de agua, "
    "redunca, impala de cara negra, gerenuk=gacela jirafa, alcéfalo=búbalo, damalisco, oribí, duiker, steenbok, klipspringer, nyala, "
    "kudú menor, gran kudú, eland gigante, búfalo cafre, hiena manchada, hiena parda, hiena rayada, proteles=lobo de tierra, zorro "
    "orejudo, chacal de lomo negro, gato montés africano, gineta, civeta, ratel=tejón de la miel, mangosta rayada, damán, galago, mono "
    "vervet=vervet, mono verde, babuino oliva, buitre leonado, buitre dorsiblanco, buitre orejudo, águila volatinera, águila rapaz, "
    "milano, aguilucho, alimoche, avutarda, avutarda kori, pintada, francolín, abejaruco, carraca, tejedor=pájaro tejedor, picabueyes, "
    "estornino, garcilla bueyera, marabú africano, tántalo, ibis, jabirú, ave martillo, picozapato, turaco, cálao terrestre, agama, "
    "varano del Nilo=varano, tortuga leopardo, víbora bufadora, boomslang, cobra escupidora, pitón de roca, mamba verde, mantis, "
    "termitero, hormiga legionaria, garrapata, rinoceronte de labios cuadrados",
 4: "hirola, topi del Serengueti, tsessebe, alcéfalo rojo, búbalo de Lichtenstein, cobo de Lechwe=lechwe, puku, redunca común, antílope "
    "jeroglífico, impala común, órix de El Cabo=gemsbok, órix beisa, dik-dik de Kirk, antílope real, facóquero común, licaón pintado, "
    "gato de patas negras, mangosta enana, mangosta de cola blanca, ardilla terrestre, liebre saltadora=liebre saltarina, pangolín, "
    "musaraña elefante, erizo africano, cigüeña de Abdim, cigüeña lanuda, grulla carunculada, avestruz somalí, sisón, ganga, corredor, "
    "alcaraván, chorlito, tejedor de Lichtenstein, viuda, bulbul, bucerótido, cálao piquigualdo, cálao piquirrojo, águila de Wahlberg, "
    "águila culebrera, gavilán, cernícalo, halcón lanario, buitre cabeciblanco, buitre torgo",
 5: "beira, dibatag, gacela de Speke, gacela de Soemmerring, gacela dama, dorcas, rinoceronte negro oriental, jirafa de Rothschild, "
    "jirafa de Kordofán, jirafa nubia, cebra de montaña, zorro de El Cabo, zorro de Rüppell, otocion, ictonix, gineta de El Cabo, "
    "civeta africana, mangosta de Selous, mangosta amarilla, mangosta lanuda, grulla coronada cuelligrís, sisón moñudo, búho lechoso, "
    "búho real africano, autillo, chotacabras, camaleón de Jackson, gecko, eslizón",
},
"en_iglesia": {
 1: "altar, cruz=crucifijo, bancos=banco, velas=vela, cura=sacerdote=párroco, confesionario, campana=campanas, Biblia, agua bendita, "
    "pila bautismal, vidrieras=vidriera, santos=imágenes=estatuas, Virgen, órgano, Jesucristo=Cristo=Jesús, púlpito",
 2: "campanario, retablo, cáliz, hostia=hostias=obleas, vino, sagrario, custodia, incienso, incensario=botafumeiro, misal, atril, "
    "ambón, cirio, cirio pascual, lamparilla, candelabro, rosario, cepillo=limosnas=cepillo de las limosnas, monaguillo, sacristán, "
    "sacristía, coro, feligreses=fieles=creyentes, misa, comunión, bautizo, boda, funeral, nave, nave central, cúpula, columnas, "
    "bóveda, arcos, capillas=capilla, cripta, claustro, torre, pórtico=porche, puerta, estampas, hojas parroquiales=hoja parroquial, "
    "cantorales, libro de cantos, guitarra, coro parroquial, reclinatorio, Via Crucis=estaciones del Via Crucis, belén, nacimiento, "
    "flores, mantel del altar, monja=monjas, obispo, diácono, catequista, catequesis, beata=beatas, señoras mayores, ataúd, novios, "
    "padrinos, bebé, mantilla, sotana, casulla, estola, alba, palio, cruz procesional, pasos=paso, Cristo crucificado, la Virgen María, "
    "San José, ángel=ángeles, querubines, frescos=pinturas, cuadros",
 3: "presbiterio, crucero, transepto, ábside, girola, deambulatorio, triforio, rosetón, tímpano, arquivolta, contrafuertes, arbotantes, "
    "pináculos, gárgolas, linterna, espadaña, atrio, nártex, baptisterio, osario, sepulcros=tumbas, lápidas, patena, copón, vinajeras, "
    "purificador, corporal, palia, manutergio, acetre, hisopo, naveta, lavabo, custodia procesional, ostensorio, relicario, reliquias, "
    "exvotos, ofrendas, velas votivas=velas eléctricas, lampadario, lámpara del Santísimo=lámpara del sagrario, sillería del coro, "
    "facistol, cantoral, órgano de tubos, tribuna, coro alto, celosía, confesor, penitente, penitencia, absolución, sermón=homilía, "
    "evangelio, lecturas, salmo, leccionario, evangeliario, breviario, catecismo, devocionario, misal romano, cíngulo, amito, "
    "dalmática, capa pluvial, roquete, sobrepelliz, solideo, mitra, báculo, anillo episcopal, humeral, paño de hombros, ornamentos, "
    "vestiduras, Cristo yacente, Dolorosa, Piedad, Inmaculada, Sagrado Corazón, Niño Jesús, santo patrón, patrona, pila de agua "
    "bendita=benditera, aguabenditera, hachones, candeleros, ciriales, cruz alzada, mesa de ofrendas, buzón de intenciones, libro de "
    "firmas, tablón de anuncios, horario de misas, megafonía, micrófono, calefacción, ventiladores, datáfono, folletos, palomas, "
    "murciélagos, silencio, eco, frío, olor a incienso",
 4: "cancel, cancela, verja, reja, comulgatorio, barandilla del presbiterio, sede, cátedra, credencia, templete, baldaquino, ciborio, "
    "tabernáculo, retablo mayor, retablo barroco, predela, banco del retablo, ático, camarín, trasaltar, trascoro, capilla mayor, "
    "capilla del Santísimo, capilla bautismal, capilla de los pies, sacristía mayor, antesacristía, cajonería, ropero de ornamentos, "
    "archivo parroquial, libros de bautismo=libro de bautismos, partidas de nacimiento, libro de difuntos, esquilón, matraca, carraca, "
    "carillón, reloj de la torre=reloj, veleta, cigüeñas=nido de cigüeñas, gallo de la veleta, pararrayos, campanero, palmas, ramos de olivo, "
    "ceniza, cenizas del Miércoles de Ceniza, aceite=óleos, santos óleos, crisma, monumento de Jueves Santo=monumento, sepulcro de Viernes Santo, "
    "paso de palio, costaleros, capirotes, nazarenos, cofradía=hermandad, estandarte, guion, pendón, cruz de guía, bacalao, varas, misa "
    "del gallo, cantos gregorianos=gregoriano, villancicos, Aleluya, Gloria, Ave María, Padre Nuestro=Padrenuestro, Credo",
 5: "lipsanoteca, ara, piedra de ara, mesa de altar, frontal de altar, antipendio, sacras, conopeo, velo del sagrario, velo humeral, "
    "purificadores, cubrecáliz, bolsa de corporales, pila de abluciones, lavatorio, sacrarium, piscina litúrgica, cimborrio, linterna "
    "gótica, trompas, pechinas, nervaduras, claves de bóveda, triforios, clerestorio=claristorio, jambas, mainel=parteluz, columnas "
    "salomónicas, estípites, rocalla, churrigueresco, plateresco, mudéjar, artesonado, alfarje, armadura de par y nudillo, coro de los "
    "beneficiados, misericordias, sitiales, tenebrario, candelero de tinieblas, triángulo de tinieblas, cirio de tinieblas, matracas de "
    "Semana Santa",
},
})

MANO.update({
"forma_comer": {
 1: "zampar=zamparse=zampárselo, jalar=jalarse, jamar=jamarse, papear, devorar, engullir, tragar=tragarse, manducar, picar=picar algo, "
    "ponerse las botas, ponerse morado, atiborrarse, comer como una lima, mover el bigote, llenar la panza=llenar la tripa, darse un atracón=pegarse un atracón=atracón",
 2: "picotear, mordisquear, mascar=masticar, roer, saborear, degustar, catar, probar, tomar, ingerir, alimentarse, nutrirse, almorzar, desayunar, merendar, "
    "cenar, tapear, ir de tapas=ir de tapeo, ir de pinchos=pinchar, picar entre horas, matar el gusanillo, llenar el buche, llenar el estómago, "
    "atracarse, hartarse=darse un hartazgo, empacharse=darse un empacho, hincharse=hincharse a comer=ponerse hasta arriba, ponerse como el Quico, "
    "ponerse ciego=ponerse ciego de comer, ponerse fino, ponerse tibio, comer a dos carrillos, comer como un cerdo, comer como un animal, "
    "comer como un pajarito, comer hasta reventar=comer a reventar, comer como si no hubiera un mañana=como si no hubiera un mañana, "
    "hincar el diente, darle al diente=dar al diente, echar un bocado=tomar un bocado=un bocado=llevarse algo a la boca, "
    "comer algo, echarse algo al cuerpo=echarse algo entre pecho y espalda=entre pecho y espalda, pegarse una comilona=comilona, "
    "pegarse un banquete=banquete, pegarse un festín=festín, pegarse un homenaje=homenaje, no dejar ni las migas, limpiar el plato=dejar el plato limpio, "
    "rebañar=rebañar el plato, mojar pan=mojar, ñam ñam=hacer ñam ñam=ñam, comérselo todo, papeo=ir a papear, jalancia=jalandria, manduca, "
    "zampabollos, glotonear, gulusmear, merendola, comida, deglutir, embuchar=embucharse, llenarse=quedarse lleno",
 3: "yantar, embaular, apiparse, llenar la andorga=andorga, sopear, chupar, lamer, sorber, chupetear, relamerse, golosinear, golosear, "
    "mandar al buche, echarse al coleto=echar al coleto, trincar, menear el bigote, darle al bigote, darle a la mandíbula=mover la mandíbula, "
    "darle a la sin hueso, morfar, morfi, jartarse, ponerse hasta las cejas, ponerse hasta las trancas, ponerse tibio de comer, ponerse como un cerdo, "
    "comer como un león=comer como una fiera, comer como un regimiento=comer por cuatro=comer por dos=comer por tres, comer de gorra=gorronear, "
    "comer de tenedor, comer de cuchara, comer a la carta, comer de picoteo, hacer una comida=hacer las comidas, hacer un pica pica=pica pica, "
    "hacer un piscolabis=piscolabis, tentempié, refrigerio, bocata=echar un bocata, avituallarse, repostar, hacer acopio, recargar pilas, "
    "matar el hambre=quitarse el hambre=saciar el hambre=saciarse, saciar, satisfacer el apetito, reponer fuerzas, cebarse, engordar, "
    "ir de comilona, dar buena cuenta, hacer los honores, aprovisionarse, triturar, zamparse un plato, papar",
 4: "manducatoria, condumio, pitanza, almorzar fuerte, hacer penitencia, engolosinarse, regalarse, banquetear, ingurgitar, manyar, jamancia, "
    "comer a dos manos, comer con los ojos, comer a mesa puesta, comer a la sopa boba=vivir de la sopa boba",
 5: "",
},
"tiene_puertas": {
 1: "casa=una casa=vivienda, coche=automóvil, armario, nevera=frigorífico=frigo, horno, microondas, lavadora, avión, autobús=bus, tren, metro, ascensor, "
    "habitación=cuarto, edificio, garaje, tienda",
 2: "lavavajillas=lavaplatos, secadora, congelador, taxi, furgoneta, camión, ambulancia, coche de bomberos, coche patrulla=coche de policía, tranvía, "
    "vagón, autocaravana=caravana, helicóptero, barco, crucero, ferry, yate, submarino, nave espacial, cohete, tanque, tractor, limusina, carruaje=carroza, "
    "castillo, palacio, catedral, iglesia, ermita, capilla, templo, mezquita, sinagoga, museo, colegio=escuela, instituto, universidad, hospital, oficina, "
    "hotel, banco, cárcel=prisión, celda, calabozo, mazmorra, estadio, cine, teatro, discoteca, bar, restaurante, centro comercial, supermercado, "
    "farmacia, ayuntamiento, piso, chalet, ático, sótano, buhardilla=desván, trastero, despensa, baño=cuarto de baño, cocina, salón, dormitorio, "
    "portal, granja, establo, cuadra, granero, gallinero, cabaña, caseta, chiringuito, quiosco, cabina telefónica=cabina, ducha=cabina de ducha=mampara, "
    "probador, fotomatón, caja fuerte, cámara acorazada, jaula, transportín, casa de muñecas=casa de Barbie, calendario de Adviento, reloj de cuco=cuco, "
    "taquilla, consigna, buzón, vitrina, aparador, alacena, mueble bar, armario empotrado, vestidor, mesilla=mesita de noche, mueble de baño, "
    "botiquín, zapatero, estufa de leña=estufa, chimenea, caldera, valla, muralla, ciudad amurallada, tienda de campaña",
 3: "montacargas, telecabina=cabina del teleférico, teleférico, funicular, monorraíl, autobús urbano, autocar, minibús, monovolumen, todoterreno, "
    "deportivo, descapotable, cabina de camión, cabina del avión=cabina del piloto, carlinga, cápsula espacial, estación espacial, nave, Tardis, "
    "armario de Narnia, caballo de Troya, arca de Noé, Bolsón Cerrado, casa de jengibre, carroza de Cenicienta, "
    "pajarera=casa de pájaros, palomar, conejera, perrera, caseta del perro, cochera, cobertizo, almacén, nave industrial, hangar, búnker, refugio, "
    "albergue, casa rural, mansión, rascacielos, mausoleo, panteón, cripta, sagrario=tabernáculo, confesionario, tríptico, "
    "horno de leña, horno de pan, horno de pizza, barbacoa, vinoteca=vinera, cava, bodega, camerino, sauna, baño turco, cámara frigorífica, "
    "cámara de congelación, armario eléctrico=cuadro eléctrico=caja de fusibles, contador de la luz=contador, arqueta, "
    "armario de contadores, caja de registro, reloj de pared, reloj de pie, mueble, cómoda, cristalera, librería=estantería con puertas, "
    "zapatero de entrada, recibidor, pasillo, terraza, balcón, patio, jardín, huerto, parque, cementerio, finca, cortijo, masía, pazo, caserío, hórreo, "
    "portón, puerta giratoria, verja, cancela, puerta de garaje, vagón de metro, vagón de tren, coche cama, "
    "camión de la basura, grúa, excavadora, carretilla elevadora, golf, atracción de feria, "
    "casa del terror=pasaje del terror, noria, cabina de la noria, góndola, cabina de peaje=peaje, garita, torreta, faro, molino, molino de viento, "
    "torre, campanario, aduana, estación, andén con puertas, aeropuerto, puerta de embarque, finger=pasarela de embarque, terminal",
 4: "armario de la ropa blanca, armario ropero=ropero, chifonier, bargueño, escritorio de persiana, secreter, buró, alhacena, fresquera, "
    "cofre, joyero, caja de música, reloj de bolsillo=saboneta, guardapelo, camafeo, relicario, custodia, "
    "casillero, fichero, archivador, nicho, columbario, horno crematorio, incubadora, cámara hiperbárica, quirófano, UCI, ambulancia de rescate, "
    "furgón policial, furgón blindado, coche blindado, papamóvil, berlina, sedán, coupé, tres puertas, cinco puertas, coche de tres puertas, "
    "coche de cinco puertas, góndola del teleférico, cabina de grúa, locomotora, máquina del tren, cabina de conducción, "
    "carromato, carreta, diligencia, calesa, tartana, palanquín, litera, carroza fúnebre, coche fúnebre, autobús escolar, autobús de dos pisos, "
    "tranvía de Lisboa, cable car, calabaza de Cenicienta, cabaña del árbol=casa del árbol, cabaña de madera, cabina de vigilante, "
    "puesto de socorrista, caseta de playa, caseta de feria, casa prefabricada, contenedor marítimo=contenedor, búnker antiaéreo, "
    "refugio antiatómico, sala de pánico, habitación del pánico, pasadizo secreto, puerta secreta, laberinto, escape room, casa encantada",
 5: "",
},
"cancion_oreja": {
 1: "Rosas, La playa, Puedes contar conmigo, Cuídate, El 28, París, Soledad, Muñeca de trapo, 20 de enero=Veinte de enero, Dulce locura",
 2: "Pop, Jueves, Inmortal, Geografía, Deseos de cosas imposibles, Historia de un sueño, Perdida, Vestido azul, Mariposa, La paz de tus ojos, "
    "Cometas por el cielo, El último vals, Europa VII=Europa 7, Cuéntame al oído, Pesadilla, Lloraré las penas, Qué puedo pedir, Dile al sol, "
    "El libro, Soñaré, Viejo amigo, Tú y yo, La chica del gorro azul, En mi lado del sofá, Manhattan, Irreversible, Escapar, Bonustrack, Tic tac, "
    "La niña que llora en tus fiestas, Nuestra casa a la izquierda del tiempo, Más, La curva del olvido, Las noches que no mueren, Día cero, Verano, "
    "Diciembre, Estoy contigo, El planeta imaginario, Abrázame, Te pareces tanto a mí, Desde el puerto, La estrella y la luna, Mañana, Adiós, "
    "Noche, Vuelve, Apareces tú, Un mundo mejor, Tantas cosas que contar, Sola, Pequeña, Durante una mirada",
 3: "",
 4: "",
 5: "",
},
"personaje_pitufos": {
 1: "Papá Pitufo=Papa Pitufo, Pitufina, Gargamel, Azrael, Pitufo Gruñón=Gruñón, Pitufo Filósofo=Filósofo, Pitufo Fortachón=Fortachón, "
    "Pitufo Bromista=Bromista, Pitufo Goloso=Goloso, Pitufo Perezoso=Perezoso, Pitufo Torpe=Torpe, Pitufo Vanidoso=Vanidoso, Pitufo=un pitufo=Los Pitufos",
 2: "Pitufo Poeta=Poeta, Pitufo Pintor=Pintor, Pitufo Músico=Músico, Pitufo Granjero=Granjero, Pitufo Manitas=Manitas, Pitufo Tímido=Tímido, "
    "Pitufo Dormilón=Dormilón, Bebé Pitufo=Pitufo Bebé, Abuelo Pitufo, Sassette, Pitufo Cocinero=Cocinero, Pitufo Sastre=Sastre, "
    "Pitufo Soñador=Soñador, Pitufo Salvaje=Salvaje, Pitufo Miedoso=Miedoso, Pitufo Sabio, Pitufo Listo, Pitufo Gafotas=Pitufo Gafitas, "
    "Pitufo Valiente, Pitufo Payaso, Pitufo Leñador, Pitufo Minero, Pitufo Médico, Pitufo Despistado, Pitufo Reportero, Pitufo Albañil, "
    "Pitufo Mago, Pitufo Cartero, Pitufo Jardinero, Pitufo Panadero, Pitufo Pescador, Pitufo Explorador, Pitufo Inventor, Pitufo Llorón, "
    "Pitufo Enamorado, Pitufo Gafas, Pitufos Traviesos, Vexy, Hackus, Johan, Pirluit, Johan y Pirluit, Pitufo Sin Nombre, Razamel, Abuela Pitufa",
 3: "Pitufilia, Nat=Pitufo Nat, Slouchy, Snappy, Pitufitos, Pitufo Robot=Pitufo Mecánico, Nanny Pitufa=Nanny, Pitufo Gigante, "
    "Puppy=el perro Puppy, Escrúpulo, Bocazas, Hogatha=Hogata, Homnibus=mago Homnibus, Balthazar=Lord Balthazar, Patrick Winslow, Grace Winslow, "
    "Odile, Pitufina Tormenta=Tormenta, Pitufina Lirio=Lirio, Sauce=Pitufina Sauce, Pitufina Flor, Pitufo Negro=Pitufos Negros, "
    "Rey Pitufo=Pitufo Rey, Pitufo Fantasma, Pitufo Ecologista=Pitufo Naturalista",
 4: "Smurfette, Papa Smurf, Brainy, Hefty, Handy, Jokey, Greedy, Lazy, Clumsy, Vanity, Grouchy, Harmony, Grandpa Smurf, Baby Smurf, "
    "Clockwork Smurf, Smurfstorm, Smurfwillow, Smurflily, Smurfblossom, Peyo, Rey Gerard, Pitufo Reportero, Pitufo Cartero",
 5: "",
},
"ciudad_asturias": {
 1: "Oviedo=Uviéu, Gijón=Xixón, Avilés, Mieres, Langreo=Llangréu, Llanes, Cangas de Onís=Cangues d'Onís, Ribadesella=Ribeseya, Siero, "
    "Villaviciosa, Cudillero=Cuideiru, Luarca, Covadonga, Pola de Siero=La Pola Siero=La Pola",
 2: "Navia, Tapia de Casariego=Tapia, Castropol, Vegadeo, Grado=Grau, Pravia, Salas, Tineo=Tinéu, Cangas del Narcea=Cangues del Narcea, "
    "Valdés, Luanco=Lluanco, Candás, Gozón, Carreño, Castrillón, Piedras Blancas, Salinas, Corvera, Llanera, Lugones=Llugones, Posada de Llanera=Posada, "
    "Noreña, Nava, Infiesto, Piloña, Arriondas=Les Arriondes, Parres, Colunga, Lastres, Tazones, Cabrales, Arenas de Cabrales=Arenas, Bulnes, "
    "Sotres, Poncebos, Lena, Pola de Lena=La Pola de Lena, Aller, Cabañaquinta, Moreda, Laviana, Pola de Laviana, La Felguera, Sama, Sama de Langreo, "
    "El Entrego=L'Entregu, San Martín del Rey Aurelio, Sotrondio, Turón, Ujo, Figaredo, Riosa, Morcín, Teverga, Proaza, Quirós, Somiedo, "
    "Pola de Somiedo, Belmonte de Miranda=Belmonte, Taramundi, Boal, Coaña, El Franco, La Caridad, Puerto de Vega, Figueras, Muros de Nalón, "
    "Soto del Barco, San Juan de la Arena, Trubia, Colloto, La Corredoria, Caso, Campo de Caso, Sobrescobio, Ribadedeva, Colombres, Panes, "
    "Peñamellera Baja, Peñamellera Alta, Posada de Llanes, Nueva, Celorio, Barro, Niembro, Poo, Bustio, Cadavedo, Ortiguera, Viavélez",
 3: "Allande, Pola de Allande, Amieva, Bimenes, Cabranes, Candamo, Caravia, Degaña, Grandas de Salime=Grandas, Ibias, "
    "San Antolín de Ibias, Illano, Illas, Las Regueras, Onís, Benia de Onís, Ponga, San Juan de Beleño=Beleño, Pesoz, Ribera de Arriba, "
    "Soto de Ribera, San Martín de Oscos, Santa Eulalia de Oscos, Villanueva de Oscos, Los Oscos, San Tirso de Abres, Santo Adriano, Villanueva "
    "de Santo Adriano, Sariego, Vega de Sariego, Villayón, Yernes y Tameza, Alles, Carreña de Cabrales=Carreña, Tielve, Puertas de Vidiago=Vidiago, "
    "Pendueles, Andrín, Cue, Porrúa, Pría, Llames de Pría, Cuevas del Agua, Villahormes, Naves, Hontoria, Cardoso, Ballota, Caravia Alta, "
    "Prado de Caravia, La Isla, Gobiendes, Lue, Luces, Fuentes, Selorio, Quintes, Quintueles, Amandi, El Puntal, Rodiles, "
    "Valdediós, Cabranes, Santa Eulalia de Cabranes, Torazo, Sevares, Villamayor, Ceceda, Coya, Llames, Bimenes, Martimporra, Blimea, Barredos, "
    "Tuilla, Ciaño, Riaño, Lada, Barros, Bendición, Cerezales, Felechosa, Pajares, Puerto de Pajares, Campomanes, Rioseco, "
    "Tanes, Bueres, Collanzo, Moreda de Aller, Santa Eulalia de Morcín, La Foz de Morcín=La Foz, Lugo de Llanera, Bobes, "
    "Vega del Rey, Llanos de Somerón, Bustiello, Santullano, Mieres del Camino, Seana, Loredo, Olloniego, Tudela Veguín, "
    "Las Caldas, Udrión, San Claudio, Latores, Naranco, Monte Naranco, La Manjoya, Trubia, Cornellana, La Espina, "
    "Navelgas, Soto de Luiña, Novellana, Cadavedo, Querúas, Barcia, Trevías, Paredes, Otur, Almuña, Villademoros, Busto, Puerto de Vega, "
    "Andés, Anleo, Ortiguera, Mohías, Valdepares, Viavélez, Porcía, Brul, Serantes, Salave, Campos y Salave, "
    "Barres, Tol, Abres, Piantón, Molejón",
 4: "Bárcena del Monasterio, Tuña, Corias, Cibuyo, Leitariegos, Brañas de Leitariegos, Gedrez, Larón, Cerredo, Rengos, Moal, Muniellos, "
    "San Antolín, Valle de Lago, Pigüeña, Saliencia, La Riera, Villar de Vildas, Gúa, Aguasmestas, "
    "Bermiego, Entrago, San Martín de Teverga=La Plaza, Villanueva, Caranga, Tuñón, Villamejil, Bárzana, Ricabo, "
    "Muñón Cimero, Cortes, Villamarín, Malvedo, Villar de Casomera, Herías, Tiraña, Barredos, El Condado, "
    "Rioseco de Sobrescobio, Soto de Agues, Tarna, Bezanes, Orlé, Pendones, Beleño, Sobrefoz, Taranes, Viboli, "
    "Sames, Precendi, Mian, Soto de Cangas, Abamia, Corao, Margolles, Mestas de Con, Benia, Avín, Gamonedo, Demués, "
    "Poo de Cabrales, Inguanzo, Berodia, Asiego, Puertas, Arangas, Camarmeña, Lagos de Covadonga, Vega de Enol, Abándames, "
    "Llonin, Mier, Siejo, Narganes, Buelna, La Franca, Pimiango, Noriega, Vilde",
 5: "",
},
"animal_mascota": {
 1: "perro=perros=perrito, gato=gatos=gatito, pez=peces=pececito=pez de colores=pez rojo, hámster=hamster, conejo, tortuga, pájaro=pájaros, "
    "loro, periquito, canario, cobaya=conejillo de indias=cuy=cobayo, caballo",
 2: "hurón, chinchilla, jerbo, rata, ratón, erizo=erizo de tierra=erizo pigmeo=erizo africano, iguana, serpiente, culebra, gecko=geco=gecko leopardo, "
    "camaleón, pogona=dragón barbudo, lagarto, lagartija, cacatúa, agapornis=agaporni=inseparable=inseparables, ninfa=carolina=cacatúa ninfa, "
    "pez betta=betta=luchador de Siam=pez luchador, pez payaso, goldfish, carpa, carpa koi=koi, guppy, gallina, gallo, pollito, pato, cabra, oveja, "
    "cerdo=cerdito, cerdo vietnamita, minipig=mini pig=cerdito enano, poni=pony, burro=asno, axolote=ajolote, rana, sapo, araña, tarántula, "
    "cangrejo ermitaño, insecto palo, gusanos de seda=gusano de seda, caracol, tortuga de tierra, tortuga de agua, galápago, conejo enano, "
    "ardilla, ardilla coreana, paloma, codorniz, pavo, ganso=oca, vaca, ternero, yegua, potro, mula, loro gris=yaco, guacamayo, cotorra, jilguero, "
    "pinzón, diamante mandarín, perdiz, hormigas=hormiguero=granja de hormigas, mantis religiosa=mantis, escorpión=alacrán, pitón=pitón real, boa, "
    "serpiente del maíz=culebra del maíz, degú, rata dumbo, conejo belier, hámster ruso, hámster sirio, cabra enana, lombriz, gamba, cangrejo, caballito de mar",
 3: "petauro del azúcar=petauro, mofeta, octodon, ratón espinoso, jerbo de Mongolia, gerbillo, hámster roborovski, hámster chino, "
    "chinchilla lanígera, cobaya peruana, cobaya abisinia, conejo cabeza de león, conejo rex, conejo holandés, conejo de angora, liebre, "
    "pato mandarín, pavo real, faisán, gallina de Guinea=pintada, gallina sedosa, gallina enana, oca, cisne, perdiz roja, tórtola, palomo, "
    "estornino, mirlo, ruiseñor, verderón, lúgano, pardillo, camachuelo, canario timbrado, periquito australiano, cotorra de Kramer, amazona, "
    "eclectus, lori, conuro, cacatúa galah, cacatúa de moño amarillo, mainá, cuervo, urraca, búho, lechuza, halcón, cernícalo, azor, "
    "tetra neón=neón, molly, platy, escalar=pez ángel, disco=pez disco, gourami, corydora, pleco, cíclido, barbo, xipho=pez espada, danio, "
    "pez globo, pez cirujano, pez león, anémona, estrella de mar, erizo de mar, medusa, pulpo, sepia, gambas de acuario, caracoles de acuario, "
    "tritón, salamandra, rana dardo=dendrobates, rana arborícola, rana toro, sapo de vientre de fuego, cecilia, escinco=escinco de lengua azul, "
    "varano, tegu, uromastyx, basilisco, dragón de agua, anolis, iguana verde, camaleón velado, gecko crestado, gecko diurno, tortuga mediterránea, "
    "tortuga rusa, tortuga sulcata, tortuga mordedora, culebra real, serpiente rey, boa constrictor, pitón bola, "
    "escolopendra=ciempiés, milpiés, cucaracha, grillo, saltamontes, escarabajo, escarabajo rinoceronte, mariquita, mariposa, oruga, gusano de la harina, "
    "phasmido=fásmido, hoja andante, mantis orquídea, cangrejo violinista, cangrejo de río, "
    "alpaca, llama, camello, dromedario, kinkajú, suricato, fennec=zorro del desierto, "
    "zarigüeya, wallaby, canguro, mono, tití, capuchino, lémur, puercoespín, capibara, "
    "gato de Bengala, serval, caracal, perro lobo, avestruz, emú, ñandú",
 4: "jerbo egipcio, jerbo de cola gorda, rata canguro, ratón de abazones, degú de Chile, viscacha, mara, paca, agutí, conejo enano holandés, "
    "conejo mini lop, mini lop, belier enano, hámster de Campbell, hámster enano, ratón japonés, ratón danzarín, rata cola de pincel, "
    "erizo de orejas largas, musaraña, topo, lirón, lirón careto, ardilla voladora, ardilla de Richardson, ardilla listada, perrito de las praderas, "
    "marmota, chinchilla gris, hurón albino, visón, comadreja, armiño, nutria, gato almizclero, binturong, gineta, meloncillo, tejón, "
    "pez cebra, pez arcoíris, pez gato, pez de colores cometa, carpín, telescopio, oranda, burbuja, ojo celeste, pez payaso ocellaris, "
    "pez damisela, tang azul, pez mandarín, gobio, blenio, morena, raya, tiburón bambú, tiburón de arrecife, pez hacha, pez lápiz, pez cuchillo, "
    "arowana, piraña, pez pulmonado, bichir, pez hoja, killi, pez arquero, gambas cherry, gamba ámano, caracol manzana, caracol neritina, "
    "cangrejo de agua dulce, langostino, bogavante, caballito de mar enano, pez pipa, aguja de mar",
 5: "",
},
"en_circo": {
 1: "payaso=payasos, carpa=carpa de circo, trapecista=trapecistas, trapecio, malabarista=malabaristas=malabares, domador, león=leones, elefante=elefantes, "
    "acróbata=acróbatas, mago=magia=magos, palomitas, pista, equilibrista, funambulista, jefe de pista=maestro de ceremonias, caballo=caballos, "
    "tigre=tigres, animales",
 2: "contorsionista, lanzador de cuchillos, hombre bala=mujer bala, faquir=fakir, tragafuegos=tragasables, hombre forzudo=forzudo, mujer barbuda, zancudo=zancos, "
    "monociclo, bicicleta, trampolín, cama elástica, red, red de seguridad, cuerda floja, cable, aros, aros de fuego, aro, pelotas, bolos, mazas, "
    "diábolo, platos chinos, cuchillos, antorchas, fuego, látigo, jaula, foso, gradas, butacas, entradas=taquilla, público, aplausos, "
    "foco=focos, luces, música, banda, orquesta, tambor=redoble de tambor, trompeta, telón, cortina, serrín, arena, mono=monos, oso=osos, "
    "foca=focas, perro=perros, perros amaestrados, cebra, camello=camellos, jirafa, poni, caballos amaestrados, ilusionista, mimo, motoristas, "
    "esfera de la muerte=globo de la muerte, motos, caravana=caravanas, camiones, mástil, mástiles, carteles, algodón de azúcar, manzana de caramelo, "
    "chuches, refrescos, nariz roja, nariz de payaso, peluca, maquillaje, zapatones, pantalones anchos, sombrero de copa, chistera, frac, "
    "disfraces=vestuario=trajes, lentejuelas, payaso listo=carablanca, augusto, tony, número=números, espectáculo=función, risas, niños, "
    "bailarinas, gimnastas, telas aéreas=tela, ruedas, rueda de la muerte, cañón, motocicleta, globos, confeti, pompas de jabón, flores que echan agua",
 3: "contraugusto, payaso clown=clown, pierrot, arlequín, saltimbanqui=saltimbanquis, titiritero, volatinero, ventrílocuo, "
    "mentalista, escapista, hombre de goma, lanzador de hachas, tirador, domadora, amazona, écuyère, jinete, voltige, "
    "barristas, báscula=báscula coreana, mástil chino, palo chino, cuadrante aéreo, aro aéreo, cuerda lisa, trapecio volante, trapecio fijo, "
    "portor, volante, pirámide humana, rueda alemana=rueda cyr, cyr, bola de equilibrio, rola bola, slackline, monociclo de jirafa, "
    "cariocas, poi, bastón de fuego, cajas de cigarros, sombreros de malabares, hula hoop, hula hula, "
    "látigos, cuerda, cuerda vertical, columpio, columpio ruso, banquina, icariano=juegos icarianos, antipodismo, balancín, "
    "catapulta, cañón humano, diana, espadas, clavos, cama de clavos, cristales rotos, "
    "pirotecnia, efectos especiales, humo, niebla, láser, cañón de luz, seguidor, tramoya, tramoyista, técnicos, "
    "lonas, vientos, cúpula, pista central, tres pistas, palcos, platea, gradas de madera, banda de música, "
    "fanfarria, director de pista, presentador, speaker, acomodador, vendedor de palomitas, taquillera, caravanas de los artistas, carromatos, "
    "jaulas de los animales, cuadras, establos, paja, heno, zoológico, fieras, domador de leones, leones marinos, osos bailarines, elefantes que bailan, "
    "pulgas amaestradas=circo de pulgas, enanos, gigante, hombre más alto del mundo, freak show, feria, Circo del Sol=Cirque du Soleil, Circo Price, "
    "Circo Mundial, Gran Circo Mundial, Circo de los Muchachos, Payasos de la Tele, Gaby Fofó y Miliki=Gaby, Fofó, Miliki, Fofito, Milikito, "
    "Emilio Aragón, Charlie Rivel, Tortell Poltrona, Dumbo, Barnum, P.T. Barnum, El gran showman=The Greatest Showman",
 4: "Rastelli, Paco Miller, Tonetti, Los Tonetti, Hermanos Tonetti, Pompoff, Thedy, "
    "Ramper, Cirque du Soleil, Circo Raluy, Circo de Hielo, "
    "Ringling Brothers, Circo de Moscú, cirque, chapiteau, carpa de dos mástiles, carpa de cuatro mástiles, maestro de pista, "
    "monsieur loyal, contraaugusto, excéntrico musical, músico excéntrico, payaso musical, entrada de payasos, reprise, "
    "parada, desfile, cabalgata, pasacalles, gran final, intermedio, entreacto, marioneta, títeres, teatro de sombras, "
    "sombras chinescas, hombre orquesta, organillo, organillero, calíope, órgano de vapor, tiovivo, noria, autos de choque, tómbola, barracas",
 5: "",
},
})

MANO.update({
"forma_miedo": {
 1: "miedo, pánico, terror, susto, canguelo, acojone=acojono=acojonamiento, cague=cagazo, pavor, yuyu, mal rollo, temor, espanto, "
    "horror, mieditis, canguis",
 2: "cagarse de miedo=cagarse=cagado=cagado de miedo=estar cagado, acojonado=estar acojonado=acojonarse, muerto de miedo=morirse de "
    "miedo, piel de gallina=se me pone la piel de gallina, pelos de punta=se me ponen los pelos de punta=con los pelos de punta, "
    "cangueli, julepe, jindama, jiña=jiñarse=jiñado, cagalera, cagueta, gallina, miedica, cobarde=cobardía, cagón, asustado=susto de "
    "muerte=un susto de muerte, aterrado=aterrorizado, espantado, atemorizado, acobardado=acobardarse, acongojado=acongojarse=congoja, "
    "angustia=angustiado, ansiedad, nervios=nerviosismo, inquietud, intranquilidad, desasosiego, zozobra, aprensión, recelo, respeto=me "
    "da respeto, repelús, escalofrío=escalofríos, sobresalto, tembleque=temblor=temblequera, fobia, paranoia, histeria, alarma, agobio, "
    "pavura, espeluzno, estremecimiento, mal cuerpo, mal trago, temblar como un flan=como un flan, temblar como una hoja, corazón en un "
    "puño=con el corazón en un puño, no llegarle la camisa al cuerpo=no me llega la camisa al cuerpo, culo prieto=con el culo prieto, "
    "mearse encima=mearse de miedo, cagarse encima=cagarse en los pantalones=cagarse vivo, quedarse helado, quedarse de piedra, "
    "quedarse blanco=ponerse blanco, achantarse=achantado, arrugarse=arrugado, rajarse=rajado, acoquinado=acoquinarse, "
    "amedrentado=amedrentarse, amilanado=amilanarse, intimidado=intimidación, pánico escénico, miedo cerval, miedo atroz, terror "
    "pánico, miedo en el cuerpo, cosica, cosilla, yuyo",
 3: "cerote, pavidez, medrosidad, medroso, timorato, pusilánime, cobardica, gallinita, apocado, espantadizo, asustadizo, canguelo "
    "tremendo, acollonat, por, fear, scared",
 4: "afraid, medo, beldurra, susto en el cuerpo, se me encoge el estómago=nudo en el estómago, se me hiela la sangre=helarse la sangre, "
    "sudor frío=sudores fríos, temblarle las piernas=me tiemblan las piernas, horripilación, espeluznante, estar en vilo",
 5: "en ascuas, angustia vital, desazón, pánico total, crisis de pánico=ataque de pánico, ataque de ansiedad, terror nocturno, pasarlo "
    "mal, pasarlas canutas, acojonarse vivo, acongojo, mieditis aguda",
},
"tiene_cuchillas": {
 1: "maquinilla=maquinilla de afeitar=cuchilla de afeitar=cuchilla=cuchillas, batidora, licuadora, picadora, cortacésped=cortadora de "
    "césped, sacapuntas, cúter=cutter, patines=patines de hielo=patín de hielo, afeitadora=máquina de afeitar=afeitadora eléctrica, "
    "Thermomix, trituradora, robot de cocina, minipimer, cortapelos=maquinilla de cortar el pelo=máquina de cortar el pelo, guillotina",
 2: "molinillo=molinillo de café, recortadora=recortadora de barba=barbero, desbrozadora, cortasetos, cortapapeles=guillotina de papel, "
    "destructora=destructora de papel=trituradora de papel, picadora de carne, cortafiambres=cortadora de fiambre=cortadora, mandolina, "
    "pelapatatas=pelador, cortaúñas, navaja, bisturí, cizalla, procesador de alimentos, Moulinex, Turmix, Taurus, batidora de vaso, "
    "vaso batidor, Gillette, Wilkinson, Bic, Braun, Philips, Schick, Venus, Mach3, quitapelusas, abrelatas, cortapizzas=cortador de "
    "pizza, espiralizador, cortaverduras, picadora de hielo=trituradora de hielo, granizadora, recortabordes=perfiladora, cosechadora, "
    "segadora, arado, rebanadora=cortadora de pan, cortador de cajas, patinaje sobre hielo, Freddy Krueger, trituradora de "
    "ramas=biotrituradora, maquinilla desechable",
 3: "cepillo de carpintero=cepillo eléctrico=garlopa, regruesadora, overlock=remalladora, plotter de corte, Cricut, quitanieves, "
    "buldócer=bulldozer, trineo, alicates de corte, tijeras de podar=podadora, cortacables, trituradora de basura, sacapuntas "
    "eléctrico, cortadora de vinilo, picadora Moulinex, extractor de zumo",
 4: "rasuradora, rastrillo, cortapelos de nariz, Baraka, Kung Lao, Kitana, cuchilla de carnicero, cortador de papel pintado, trincheta, "
    "raspador=rascador de vitrocerámica=rascador, rascavidrios, picadora de forraje, empacadora",
 5: "cortadora de azulejos, desbrozadora de cuchillas, Dorco, Wilkinson Sword, Harry's, Gillette Fusion, ProGlide, Kenwood, Bosch, "
    "Cecotec, Monsieur Cuisine, Vorwerk",
},
"cancion_sabina": {
 1: "19 días y 500 noches=19 días=diecinueve días y quinientas noches=19 dias y 500 noches, Y nos dieron las diez, Contigo, Princesa, Calle "
    "Melancolía, Pongamos que hablo de Madrid, Así estoy yo sin ti, Peor para el sol, Más de cien mentiras, Noches de boda, Por el "
    "bulevar de los sueños rotos, Medias negras, Quién me ha robado el mes de abril, Una canción para la Magdalena",
 2: "Pacto entre caballeros, Ruido, Whisky sin soda, Lo niego todo, Tan joven y tan viejo, Mentiras piadosas, Aves de paso, Barbi "
    "superstar, A la orilla de la chimenea, Amor se llama el juego, Pastillas para no soñar, Jugar por jugar, Eclipse de mar, Juana la "
    "Loca, Conductores suicidas, Cuando era más joven, Siete crisantemos, El blues de lo que pasa en mi escalera, Rebajas de enero, "
    "Caballo de cartón, Esta boca es mía, Dieguitos y Mafaldas, La del pirata cojo, Nos sobran los motivos, Y sin embargo, Yo me bajo "
    "en Atocha, Llueve sobre mojado, Ahora que, A mis cuarenta y diez, Física y química, Vinagre y rosas, Tiramisú de limón, Viudita de "
    "Clicquot, Lágrimas de plástico azul, Quien más quien menos, La orquesta del Titanic, Que se llama soledad, Con la frente marchita, "
    "Donde habita el olvido, 69 punto G, Corre dijo la tortuga, El hombre del traje gris, Resumen de noticias, Cerrado por reformas, "
    "Hotel dulce hotel, Telespectador",
 3: "Pisa el acelerador, Ciudadano cero, Una de romanos, Nube negra, Crisis, Menos dos alas, Mujeres fatal, Qué demasiao, Pero qué "
    "hermosas eran, Mi vecino de arriba, El joven aprendiz de pintor",
 4: "Y si amanece por fin, La canción más hermosa del mundo, El caso de la rubia platino, Círculos viciosos, Ataque de tos, Ocupen su "
    "localidad, Inventario, Malas compañías",
 5: "Juez y parte, Dímelo en la calle, Alivio de luto, Yo mí me contigo, Enemigos íntimos, Dos pájaros de un tiro, Joaquín Sabina y "
    "Viceversa, Ya eyaculé",
},
"personaje_casapapel": {
 1: "Tokio=Silene Oliveira=Silene, el Profesor=Profesor=Sergio Marquina=Sergio=Salvador Martín=Salva, Berlín=Andrés de "
    "Fonollosa=Andrés, Nairobi=Ágata Jiménez=Ágata, Río=Aníbal Cortés=Aníbal, Denver=Daniel Ramos, Moscú=Agustín Ramos, Lisboa=Raquel "
    "Murillo=Raquel=inspectora Murillo, Helsinki=Mirko Dragic=Mirko, Oslo=Radko Dragic=Radko, Arturo=Arturito=Arturo Román, "
    "Estocolmo=Mónica Gaztambide=Mónica, Palermo=Martín Berrote=Martín, Bogotá=Santiago López, Marsella=Jakov, Manila=Julia "
    "Martínez=Julia, Alicia Sierra=Alicia=inspectora Sierra",
 2: "Gandía=César Gandía, Tamayo=coronel Tamayo=Luis Tamayo, Ángel=Ángel Rubio, coronel Prieto=Prieto, Suárez=comandante Suárez, "
    "Cincinnati, Pamplona, Sagasta, Antoñanzas, Alison Parker=Alison, Benjamín=Benjamín Martínez, Matías=Matías Cano, Rafael=Rafa, "
    "Tatiana, Paula=Paula Vicuña, Mariví=Marivi Fuentes",
 3: "Alberto Vicuña=Alberto, Ariadna=Ariadna Cascales, Victoria, Damián",
 4: "Keila, Cameron, Bruce",
 5: "Roi, Camille, gobernador=gobernador del Banco de España",
},
"ciudad_aragon": {
 1: "Zaragoza=Saragossa, Huesca=Uesca=Osca, Teruel=Terol, Calatayud, Jaca=Chaca, Barbastro=Balbastro, Monzón, Alcañiz, Ejea de los "
    "Caballeros=Ejea, Tarazona, Utebo, Fraga, Albarracín, Sabiñánigo, Caspe, Benasque",
 2: "Binéfar, Graus, Borja, Alagón, Cuarte de Huerva, La Muela, Zuera, Tauste, La Almunia de Doña Godina=La Almunia, Andorra, "
    "Calamocha, Utrillas, Alcorisa, Valderrobres=Vall-de-roures, Mora de Rubielos, Rubielos de Mora, Aínsa=Ainsa, Biescas, Panticosa, "
    "Sallent de Gállego=Sallent, Formigal, Canfranc, Ansó, Hecho=Echo, Torla=Torla-Ordesa, Broto, Alquézar, Benabarre, Tamarite de "
    "Litera=Tamarite=Tamarit de Llitera, Sariñena, Grañén, Almudévar, Ayerbe, Daroca, Belchite, Cariñena, Épila, Gallur, Pedrola, "
    "Villanueva de Gállego, María de Huerva, Pina de Ebro=Pina, Quinto, Mequinenza=Mequinensa, Fuentes de Ebro, Ricla, Illueca, Brea de "
    "Aragón, Ateca, Ariza, Cantavieja, Mirambel, Montalbán, Monreal del Campo, Cella, Calaceite=Calaceit, Calanda, Híjar, Alcorisa, Sos "
    "del Rey Católico=Sos, Uncastillo, Sádaba, Alhama de Aragón, Nuévalos, Castejón de Sos, Villanúa, Bielsa, Boltaña, Cerler, Loarre, "
    "Beceite=Beseit, Sarrión, Figueruelas, Casetas, Mallén, Alfajarín, La Puebla de Alfindén, Cadrete, Fuendetodos, Maella, Escatrón, "
    "Albalate del Arzobispo, Valdelinares, Alcalá de la Selva, Galve, Riglos, Gallocanta",
 3: "Leciñena, Perdiguera, Villamayor de Gállego, San Mateo de Gállego, Nuez de Ebro, Villafranca de Ebro, Osera de Ebro, Pastriz, "
    "Botorrita, Mozota, Muel, Jaulín, Azuara, Herrera de los Navarros, Aguarón, Cosuenda, Paniza, Aladrén, Longares, Almonacid de la "
    "Sierra, Alfamén, Calatorao, Lumpiaque, Rueda de Jalón, Urrea de Jalón, Plasencia de Jalón, Bardallur, Grisén, Pinseque, Novillas, "
    "Magallón, Ainzón, Fuendejalón, Ambel, Bulbuente, Vera de Moncayo, Trasmoz, Añón de Moncayo, Litago, Lituénigo, Los Fayos, "
    "Torrellas, Malón, Tabuenca, Maluenda, Paracuellos de Jiloca, Morata de Jiloca, Fuentes de Jiloca, Villafeliche, Munébrega, Terrer, "
    "Aniñón, Villarroya de la Sierra, Torralba de Ribota, Cervera de la Cañada, Embid de Ariza, Bubierca, Ibdes, Jaraba, Calmarza, "
    "Campillo de Aragón, Used, Tornos, Bello, Odón, Morata de Jalón, Cetina, Remolinos, Alcalá de Ebro, Cabañas de Ebro, Torres de "
    "Berrellén, Sobradiel, Boquiñeni, Pradilla de Ebro, Luceni, Gotor, Jarque, Sestrica, Aranda de Moncayo, Calcena, Purujosa, Mesones "
    "de Isuela, Tierga, Trasobares, Biota, Luna, Castejón de Valdejasa, Erla, Luesia, Biel, Layana, Castiliscar, Valpalmas, Ardisa, "
    "Santa Eulalia de Gállego",
 4: "Murillo de Gállego, Agüero, Nonaspe, Fabara, Fayón, Chiprana, Sástago, Alborge, Gelsa, Velilla de Ebro, Bujaraloz, La Almolda, Gea "
    "de Albarracín, Bronchales, Orihuela del Tremedal, Frías de Albarracín, Tramacastilla, Noguera de Albarracín, Griegos, Guadalaviar, "
    "Villar del Cobo, Calomarde, Royuela, Moscardón, Santa Eulalia del Campo, Villarquemado, Caminreal, Burbáguena, Báguena, Luco de "
    "Jiloca, Bañón, Ojos Negros, Villafranca del Campo, Alfambra, Perales del Alfambra, Aliaga, Escucha, Martín del Río, Ejulve, "
    "Molinos, Castellote, Aguaviva, Mas de las Matas, La Ginebrosa, Foz-Calanda, Castelserás, Torrecilla de Alcañiz, Valdealgorfa, "
    "Valjunquera, La Codoñera, Belmonte de San José, La Fresneda, Cretas, Mazaleón, Urrea de Gaén, Alloza, Ariño, Oliete, Alacón, "
    "Muniesa, Lécera, Azaila, Vinaceite, Jatiel, Samper de Calanda, Manzanera, Albentosa, Valbona, Formiche Alto, Cabra de Mora, "
    "Linares de Mora, Mosqueruela, Puertomingalvo, La Iglesuela del Cid, Tronchón, Villarluengo, Fortanete, Villarroya de los Pinares, "
    "Allepuz, Gúdar, Camarena de la Sierra, Villel, Libros, Riodeva, Cedrillas, Corbalán, El Pobo",
 5: "Yebra de Basa, Fiscal, Campo, Seira, Sahún, Villanova, Chía, Anciles, Eriste, Bonansa, Montanuy, Capella, La Puebla de Castro, El "
    "Grado, Naval, Abizanda, Colungo, Adahuesca, Bierge, Rodellar, Castejón del Puente, Berbegal, Peralta de Alcofea, Tardienta, Gurrea "
    "de Gállego, Nueno, Arguis, Siétamo, Angüés, Casbas de Huesca, Castiello de Jaca, Aísa, Borau, Jasa, Aragüés del Puerto, Siresa, "
    "Fago, Santa Cilia, Puente la Reina de Jaca, Berdún, Santa Cruz de la Serós, Bailo, Tramacastilla de Tena, Sandiniés, Escarrilla, "
    "Lanuza, El Pueyo de Jaca, Hoz de Jaca, Alcampell, San Esteban de Litera, Albelda, Altorricón, Castillonroy, Baells, Camporrells, "
    "Estopiñán, Torrente de Cinca, Candasnos, Ballobar, Zaidín, Velilla de Cinca, Osso de Cinca, Belver de Cinca, Alcolea de Cinca, "
    "Albalate de Cinca, Binaced, Pueyo de Santa Cruz, Pomar de Cinca, Santalecina, Conchel, Selgua, Estadilla, Fonz, Peralta de la Sal, "
    "Azanuy, Esplús, Ontiñena, Lanaja, Castejón de Monegros, Peñalba, Bolea, Garrapinillos, Monzalbarba, Montañana, Peñaflor, Juslibol, "
    "Movera, Alfocea",
},
"animal_selva": {
 1: "mono=monos, tigre, jaguar, leopardo, gorila, chimpancé, loro, tucán, serpiente, anaconda, cocodrilo, elefante, orangután, "
    "guacamayo, perezoso, pantera=pantera negra",
 2: "boa=boa constrictor, pitón, caimán, tapir, capibara=carpincho, oso hormiguero, puma, ocelote, rana, rana venenosa=rana dardo=rana "
    "flecha, iguana, camaleón, mono araña, mono aullador, tití, bonobo, mandril, lémur, okapi, gibón, tarsero, colibrí, cacatúa, ave "
    "del paraíso, pavo real, quetzal, piraña, anguila eléctrica, armadillo, coatí, kinkajú, murciélago, hormiga=hormigas, "
    "termita=termitas, araña, tarántula, mariposa, mariposa morfo, escarabajo, mosquito, ciempiés, escorpión, tigre de Bengala, tigre "
    "de Sumatra, leopardo nublado, oso malayo, rinoceronte, pecarí, nutria gigante, delfín rosado, manatí, tortuga, lagarto, gecko, "
    "basilisco, cobra=cobra real, mamba=mamba verde, víbora, salamandra, sapo, hoatzín, harpía=águila harpía, loro gris, casuario, "
    "pitón reticulada, gavial, hormiga bala, hormiga cortadora de hojas, avispa, abeja, sanguijuela, caracol, cucaracha, insecto palo, "
    "mantis, cigarra, luciérnaga, macaco, mono capuchino, mono ardilla",
 3: "tamarino, mono narigudo=nasique, hipopótamo pigmeo, pangolín, civeta, binturong, puercoespín, agutí, paca, oso de anteojos, "
    "margay, jaguarundi, tigrillo, gorila de montaña, elefante asiático, elefante de bosque, cálao, rana arborícola, rana de ojos "
    "rojos, ranita de cristal, serpiente coral=coral, arapaima=paiche, bagre=pez gato, escolopendra, araña bananera=araña del plátano, "
    "ara, bongo, duiker, nutria, langur, loris, gálago, aye-aye, fosa, olingo, sakí, uakarí, mono nocturno, mono león dorado=tití león "
    "dorado=tamarino león, marmoset, perezoso de tres dedos",
 4: "perezoso de dos dedos, ciervo ratón, turaco, guacamayo jacinto, aracari, tángara, manaquín, gallito de las rocas, trogón, martín "
    "pescador, guácharo, águila monera, faisán, gallo bankiva, terciopelo=fer-de-lance, cascabel muda=bushmaster, víbora de foseta, "
    "iguana verde, lagarto Jesucristo, tortuga de río, matamata, cecilia, raya de agua dulce, pez disco, neón, candirú, escarabajo "
    "Hércules, escarabajo rinoceronte, escarabajo Goliat",
 5: "insecto hoja, tarántula Goliat, araña errante, rinoceronte de Sumatra, rinoceronte de Java, tapir malayo, mono colobo=colobo, mono "
    "de Diana, cercopiteco, mangabey, drill, siamang, chimpancé pigmeo, ocelote, gato de Borneo, tigre malayo, pitón birmana, boa "
    "esmeralda, serpiente liana, dragón volador, rana de Darwin, sapo de caña, pecarí de collar, Baloo, Bagheera, Shere Khan, Kaa, Rey "
    "Louie, Chita, King Kong",
},
"en_barco": {
 1: "ancla, timón, vela=velas, mástil, capitán, marinero=marineros, salvavidas, camarote=camarotes, cubierta, proa, popa, bote "
    "salvavidas=botes salvavidas, motor, bandera, puente de mando=puente, chaleco salvavidas=chaleco",
 2: "babor, estribor, baño=aseo=wc=váter, ducha, cama, ventana, puerta, lavabo, quilla, casco, bodega, cabina, camarero, cocina=galera, comedor, piscina, tripulación, pasajeros=pasajero, "
    "timonel, contramaestre, grumete, cocinero, oficial, sala de máquinas, máquinas, hélice, chimenea, cuerda=cuerdas, cabo=cabos, "
    "nudo=nudos, red=redes, caña de pescar=cañas de pescar, brújula, mapa=mapas, carta náutica, radar, sonar, GPS, radio, catalejo, "
    "prismáticos, mascarón de proa=mascarón, bauprés, botavara, foque, vela mayor=mayor, génova, spinnaker, escotilla, ojo de "
    "buey=portilla, barandilla=borda, pasarela, escalerilla, rampa, garaje, coches, contenedores, grúa, carga, pescado, litera=literas, "
    "hamaca=hamacas, bar, restaurante, casino, discoteca, teatro, spa, gimnasio, tobogán, tumbonas, enfermería, médico, tienda, piloto, "
    "práctico, sirena, bocina, campana, cadena, molinete, cabrestante, defensas, bichero, remo=remos, bomba de achique",
 3: "achicador, sentina, cuaderno de bitácora=bitácora, sextante, rosa de los vientos, compás, sonda, ecosonda, cofa, vigía, palo "
    "mayor, trinquete, mesana, verga=vergas, jarcia=jarcias, obenques, estay, drizas, escotas, aparejo, polea=poleas, winch, cornamusa, "
    "bandera pirata=Jolly Roger, cañón=cañones, pirata=piratas, tesoro, cofre, ron, polizón, maquinista, primer oficial, sobrecargo, "
    "aro salvavidas, balsa salvavidas, bengala=bengalas, extintor, lancha, neumática=zódiac, kayak, moto de agua, nasas, cebo, "
    "tablón=plancha, ratas, remeros, mareo, gaviotas, timonera, sala de radio, camarote del capitán, castillo de proa, toldilla, "
    "alcázar",
 4: "combés, entrepuente, sollado, pañol, santabárbara, carbonera, caldera=calderas, línea de flotación, obra viva, obra muerta, roda, "
    "codaste, sobrequilla, cuaderna=cuadernas, bao=baos, tablazón, regala, amura, aleta, espejo de popa, imbornal, escobén, bita=bitas, "
    "pescante, chalupa, tender, palangre, aparejos, jefe de máquinas, segundo oficial, radiotelegrafista, pinche, mozo, motón, roldana, "
    "mosquetón, corredera, anemómetro, barómetro, ancla de respeto",
 5: "francobordo, guindola, cabina de mando, sala de mandos, bodega de carga, tanque=tanques, depósito de combustible, gasóleo, hielo, "
    "red de arrastre, arpón, mesa de cartas, VHF, AIS, piloto automático, plotter, sonda de pesca, balizas, luces de navegación, luz de "
    "tope, fondeo, amarras, estacha, guindaste, cabullería, lona, toldo, bimini, solárium, flybridge, bañera, trampilla, achique, "
    "escora, timón de caña=caña del timón, rueda del timón, orza, sable, gratil, baluma, puño",
},
})
MANO.update({
"forma_cansado": {
 1: "cansado=cansada=cansao, agotado=agotada, reventado=reventada=reventao, muerto=muerta, hecho polvo=hecha polvo, molido=molida, "
    "rendido=rendida, exhausto=exhausta, destrozado=destrozada, fatigado=fatigada, roto=rota, baldado=baldada, sin energía=sin "
    "energías, KO=k.o.=ko=noqueado",
 2: "hecho mierda=hecho una mierda=hecha mierda=hecha una mierda=hecho caca, hecho trizas=hecha trizas, hecho cisco=hecha cisco, hecho "
    "papilla, hecho un trapo=hecha un trapo, hecho unos zorros=hecha unos zorros, hecho fosfatina, hecho migas, hecho añicos, hecho "
    "puré, hecho un guiñapo=guiñapo, derrengado=derrengada, deslomado=deslomada, extenuado=extenuada, sin fuerzas, sin pilas=sin "
    "batería=con las pilas gastadas=sin gasolina, muerto de cansancio=muerta de cansancio, muerto en vida, zombi=zombie, "
    "fundido=fundida, quemado=quemada, petado=petada=petao, derrotado=derrotada, cansadísimo=cansadísima, más muerto que vivo, no puedo"
    " más=no puedo con mi alma=no puedo ni con mi alma=no puedo ni con mi cuerpo, para el arrastre, en las últimas, "
    "arrastrándome=arrastrado, con la lengua fuera, echando el bofe=echar el bofe, sin aliento, asfixiado, cascado=cascada, "
    "frito=frita, machacado=machacada, triturado, apaleado, molido a palos, deshecho=deshecha, flojo=floja, débil, "
    "desfallecido=desfallecida, hecho un asco, agotadísimo=agotadísima",
 3: "pocho=pocha, chof, aplatanado=aplatanada, amodorrado, adormilado, somnoliento, con sueño=muerto de sueño=caerse de sueño=me caigo "
    "de sueño, desriñonado, escacharrado, mustio=mustia, lacio, consumido, muerto matao=muerta matá=muertito, reventaíto=reventadito, "
    "hecho un cromo, sin fuelle, sin chispa, bajo de pilas=bajo de batería, cansancio, agotamiento, fatiga, extenuación, quemado del "
    "trabajo=burnout=burn out, tirado=tirada, hecho un zombi, ojeroso=con ojeras, a rastras, rendidito, al límite",
 4: "escoñado=escoñada, descoyuntado, desmadejado, laso, abatido, lánguido, decaído, alicaído, mohíno, quebrantado, renqueante, "
    "derrumbado, tired, exhausted, cansat=rebentat, canso=cansa, nekatuta, fatigué, stanco",
 5: "molido como una alfombra, con el depósito vacío, hecho una braga=hecha una braga, hecho una pena, en reserva, para el desguace, "
    "más cansado que un perro, matado, reventado como un perro, groggy=grogui",
},
"tiene_cristal": {
 1: "ventana=ventanas, gafas=gafa, vaso=vasos, espejo, botella, copa, reloj, móvil=teléfono=smartphone=iPhone, pantalla, "
    "televisión=tele=televisor, coche, bombilla, puerta, escaparate, lámpara, microondas, horno, mesa",
 2: "lupa, gafas de sol, parabrisas, acuario=pecera, jarra, florero=jarrón, frasco, tarro=bote, bote de cristal, vitrina, ventanilla, "
    "lentes=lente, prismáticos, telescopio, microscopio, cámara=cámara de fotos, objetivo, mampara=mampara de ducha, ducha, "
    "invernadero, marco=marco de fotos=portarretratos, cuadro, bola de nieve, bola de cristal, reloj de arena, termómetro, lámpara de "
    "araña=araña, vitrocerámica, placa de inducción, nevera=frigorífico, lavadora, cafetera, jarra medidora, probeta, tubo de ensayo, "
    "matraz, pipeta, gafas de bucear=gafas de buceo=máscara de buceo, faros=faro, retrovisor=espejo retrovisor, foco, linterna, "
    "fluorescente, farola, semáforo, vidriera=vidrieras, rosetón, iglesia, catedral, edificio, rascacielos, balcón, claraboya, "
    "tragaluz, ojo de buey, mirilla, cristalera, puerta corredera, mostrador, tablet=tableta, ordenador=portátil, monitor, "
    "smartwatch=reloj inteligente, brújula, zapatito de cristal=zapato de Cenicienta=zapato de cristal, decantador, licorera, copa de "
    "vino, plato=platos, fuente de horno=Pyrex, jarra de cerveza, frasco de perfume=perfume, salero, aceitera, vinagrera, azucarero, "
    "cenicero, pisapapeles, figuras de cristal=figurita, bola de Navidad=bolas de Navidad, canica=canicas, terrario, autobús=bus, tren,"
    " avión, barco, ascensor, cabina telefónica, marquesina=parada de autobús, urna, botellín, tetera, tazón, taza, cuenco, bol, "
    "ensaladera, portavelas, quinqué, farol, estantería, puerta del horno",
 3: "monóculo, quevedos, anteojos, catalejo, periscopio, caleidoscopio, prisma, proyector, cámara oscura, reloj de bolsillo, termo, "
    "panel solar=placa solar, fibra óptica, botella de leche, sifón, porrón, garrafa=damajuana, frasco de mermelada, bote de conservas,"
    " ampolla, vial, cuentagotas, biberón, copa de champán, vaso de chupito=chupito, caña, catavino, lámpara de aceite, cúpula de "
    "cristal=campana de cristal, quesera, mantequera, bote de galletas=galletero, caramelera, cristalería, vajilla, mosaico, papamóvil,"
    " cristal blindado, ataúd de Blancanieves=ataúd de cristal, rosa de La Bella y la Bestia, lámpara de lava, pantalla del móvil, "
    "gafas graduadas=gafas de ver, máscara de soldar, mirador, galería, techo solar, luna del coche=luna trasera, ventanilla del coche,"
    " puerta de la ducha, fuente, lámpara de mesa, aplique, plafón, flexo",
 4: "barómetro, higrómetro, tubo de rayos catódicos, válvula de vacío, linterna mágica, retroproyector, diapositiva, bombilla de "
    "filamento, botella de Leyden, alambique, retorta, embudo de decantación, bureta, placa de Petri, portaobjetos, cubreobjetos, "
    "desecador, vidrio de reloj, campana de vacío, pantalla de plasma, vidrio templado, cristal de Murano, cristal de Bohemia, lágrima "
    "de Batavia, pecera de bola, botella de vino, mesa de cristal=mesa de vidrio, puerta de cristal, escalera de cristal, suelo de "
    "cristal, pasarela de cristal, mirador de cristal, Palacio de Cristal, pirámide del Louvre, Crystal Palace",
 5: "Skywalk, The Shard, copa de Baccarat, frasco de Chanel, Gorilla Glass, Google Glass, pantalla LCD, lámpara Tiffany, bola de "
    "discoteca, espejo de mano, espejo del baño, botella de Coca-Cola, botellín de Mahou, bote de Nocilla, tarro de Nutella",
},
"cancion_raphael": {
 1: "Mi gran noche=Gran noche=La gran noche, Escándalo, Yo soy aquel, Como yo te amo, Qué sabe nadie=Que sabe nadie, Digan lo que "
    "digan, Hablemos del amor, El tamborilero=Tamborilero, Cuando tú no estás, Estuve enamorado, En carne viva, Yo sigo siendo "
    "aquel=Sigo siendo aquel",
 2: "Al ponerse el sol, Cierro mis ojos, Desde aquel día, Balada triste de trompeta, Maravilloso corazón=Maravilloso corazón "
    "maravilloso, Los amantes, Despertar al amor, Que nadie sepa mi sufrir, Gracias a la vida, Infinitos bailes, Loco por cantar, "
    "Adoro, Toco madera",
 3: "Aleluya, Resistiré",
 4: "Ave María, Noche de paz",
 5: "",
},
"personaje_shinchan": {
 1: "Shin Chan=Shin-chan=Shinchan=Shinnosuke=Shinnosuke Nohara=Shin, Misae=Misae Nohara=madre de Shin Chan=la madre=mamá, "
    "Hiroshi=Hiroshi Nohara=padre de Shin Chan=el padre=papá, Himawari=Himawari Nohara=Hima=la hermana=hermana de Shin Chan, "
    "Nevado=Shiro=el perro=perro de Shin Chan, Kazama=Toru Kazama=Kazama Toru=Toru=Tōru, Masao=Masao Sato, Nené=Nene=Nene Sakurada, "
    "Bo=Bo-chan=Bochan=Bo Suzuki, Ultrahéroe=Action Kamen, señorita Yoshinaga=Yoshinaga=Midori Yoshinaga=Midori=señorita Midori, "
    "señorita Matsuzaka=Matsuzaka=Ume Matsuzaka=Ume, el director=director=director de la guardería=Bunta Takakura=Bunta=Takakura=Enchou",
 2: "Ai=Ai Suotome=Ai-chan, Kantam Robo=Kantam, Buriburizaemon=Buriburi=cerdito=cerdo, Nanako=Nanako Ohara=señorita Nanako, abuelo "
    "Ginnosuke=Ginnosuke=Ginnosuke Nohara=el abuelo, señorita Ageo=Ageo=Masumi Ageo, Micchi, Yoshirin, Musae=Musae Koyama",
 3: "Kuroiso, conejo de Nené=Usagi",
 4: "",
 5: "",
},
"ciudad_extremadura": {
 1: "Badajoz, Cáceres, Mérida, Plasencia, Don Benito, Almendralejo, Villanueva de la Serena, Navalmoral de la Mata=Navalmoral, Zafra, "
    "Trujillo, Coria, Montijo, Olivenza, Jerez de los Caballeros, Guadalupe",
 2: "Villafranca de los Barros, Miajadas, Moraleja, Talayuela, Hervás, Jaraíz de la Vera, Jarandilla de la Vera, Llerena, Azuaga, "
    "Fregenal de la Sierra, Castuera, Alburquerque, Valencia de Alcántara, Alcántara, Brozas, Arroyo de la Luz, Malpartida de Cáceres, "
    "Casar de Cáceres, Garrovillas de Alconétar=Garrovillas, Fuente de Cantos, Los Santos de Maimona, Burguillos del Cerro, Barcarrota,"
    " Talavera la Real, Puebla de la Calzada, Guareña, Calamonte, Lobón, San Vicente de Alcántara, Herrera del Duque, Talarrubias, "
    "Puebla de Alcocer, Cabeza del Buey, Siruela, Campanario, Quintana de la Serena, Zalamea de la Serena, Monesterio, Logrosán, "
    "Montánchez, Medellín, Orellana la Vieja, Navalvillar de Pela, Santa Amalia, Hornachos, Aceuchal, Villanueva del Fresno, Alconchel,"
    " Cuacos de Yuste, Losar de la Vera, Villanueva de la Vera, Valverde de la Vera, Garganta la Olla, Baños de Montemayor, Cabezuela "
    "del Valle, Jerte, Tornavacas, Navaconcejo, Piornal, Caminomorisco, Nuñomoral, Pinofranqueado, Casar de Palomero, Ladrillar, "
    "Casares de las Hurdes, Hoyos, San Martín de Trevejo, Valverde del Fresno, Gata, Granadilla, Galisteo, Montehermoso, Almaraz, "
    "Malpartida de Plasencia, Serradilla, Torrejón el Rubio, Pueblonuevo del Guadiana, Valdelacalzada, Guadiana, Vegaviana, Alange, La "
    "Zarza, Ribera del Fresno, Oliva de la Frontera, Higuera la Real, Segura de León",
 3: "Aldeanueva de la Vera, Madrigal de la Vera, Pasarón de la Vera, Collado, Talaveruela de la Vera, Viandar de la Vera, Robledillo de"
    " la Vera, Tejeda de Tiétar, Valdastillas, Rebollar, El Torno, Casas del Castañar, Barrado, Cabrero, Aldeanueva del Camino, Abadía,"
    " Segura de Toro, Gargantilla, Casas del Monte, La Garganta, Eljas, Robledillo de Gata, Descargamaría, Torre de Don Miguel, "
    "Villasbuenas de Gata, Perales del Puerto, Acebo, Cilleros, Santibáñez el Alto, Torrecilla de los Ángeles, Villanueva de la Sierra,"
    " Hernán-Pérez, Zarza la Mayor, Ceclavín, Acehúche, Portezuelo, Torrejoncillo, Holguera, Riolobos, Carcaboso, Aceituna, Guijo de "
    "Galisteo, Ahigal, Guijo de Granadilla, Zarza de Granadilla, Mohedas de Granadilla, Oliva de Plasencia, Casatejada, Saucedilla, "
    "Serrejón, Toril, Belvís de Monroy, Romangordo, Casas de Miravete, Higuera de Albalat, Jaraicejo, Mirabel, Pedroso de Acim, "
    "Cañaveral, Hinojal, Talaván, Monroy, Santiago del Campo, Navas del Madroño, Mata de Alcántara, Piedras Albas, Estorninos, Santiago"
    " de Alcántara, Herrera de Alcántara, Carbajo, Cedillo, Membrío, Salorino, Herreruela, Aliseda, Villar del Rey, La Codosera, La "
    "Roca de la Sierra, Puebla de Obando, Cordobilla de Lácara, La Nava de Santiago, Mirandilla, Trujillanos, San Pedro de Mérida, "
    "Valverde de Mérida, Don Álvaro, Villagonzalo, Oliva de Mérida, Puebla de la Reina, Palomas, Valdetorres, Esparragalejo, Aljucén, "
    "La Garrovilla, Arroyo de San Serván, Torremayor, Solana de los Barros, Villalba de los Barros, Hinojosa del Valle, Valencia de "
    "Mombuey, Cheles, Higuera de Vargas, Táliga, La Albuera, Valverde de Leganés, Almendral, Nogales, Salvaleón, Salvatierra de los "
    "Barros, Feria, La Parra, Santa Marta",
 4: "Fuentes de León, Cabeza la Vaca, Calera de León, Montemolín, Pallares, Usagre, Bienvenida, Calzadilla de los Barros, Medina de las"
    " Torres, Puebla de Sancho Pérez, Ahillones, Berlanga, Valverde de Llerena, Granja de Torrehermosa, Peraleda del Zaucejo, Campillo "
    "de Llerena, Higuera de Llerena, Maguilla, Retamal de Llerena, Casas de Reina, Reina, Trasierra, Fuente del Arco, Malcocinado, "
    "Valencia de las Torres, Valencia del Ventoso, Valdecaballeros, Castilblanco, Villarta de los Montes, Helechosa de los Montes, "
    "Fuenlabrada de los Montes, Garbayuela, Tamurejo, Baterno, Esparragosa de Lares, Sancti-Spíritus, Peñalsordo, Zarza Capilla, "
    "Capilla, Garlitos, Risco, Casas de Don Pedro, Acedera, Rena, Villar de Rena, Mengabril, Madrigalejo, Zorita, Valdefuentes, "
    "Alcuéscar, Aldea del Cano, Torremocha, Cañamero, Berzocana, Deleitosa, Ibahernando, Santa Cruz de la Sierra, Robledillo de "
    "Trujillo, Plasenzuela, Ruanes, Santa Ana, Conquista de la Sierra, Herguijuela, Madroñera, Garciaz, Aldeacentenera, La Cumbre, "
    "Puerto de Santa Cruz, Escurial, Villamesías, Abertura, Campo Lugar, Alcollarín",
 5: "Valdelacasa de Tajo, Peraleda de San Román, Garvín, Bohonal de Ibor, Mesas de Ibor, Fresnedoso de Ibor, Navalvillar de Ibor, "
    "Castañar de Ibor, Robledollano, Alía, Majadas, Rosalejo, Tiétar, Pueblonuevo de Miramontes, Peraleda de la Mata, Valdehúncar, "
    "Berrocalejo, El Gordo, Valdivia, Sagrajas, Gévora, Novelda del Guadiana, Villafranco del Guadiana, Entrerríos, Torrefresneda, "
    "Valdehornillos, Hernán Cortés, Vivares, Gargáligas, Zurbarán, Alvarado, Balboa, Pizarro, Barbaño, Puebla de Argeme, Rincón de "
    "Ballesteros, Obando, Yelbes, Ruecas",
},
"animal_mar": {
 1: "tiburón=tiburones, ballena=ballenas, delfín=delfines, pulpo, medusa=medusas, estrella de mar, pez payaso=Nemo, orca=ballena "
    "asesina, foca, tortuga marina=tortuga=tortuga de mar, calamar, cangrejo, caballito de mar, gamba, langosta, sardina, atún, "
    "pez=peces",
 2: "pez espada, manta raya=mantarraya=manta, raya, morena, mejillón, almeja, ostra, erizo de mar=erizo, sepia=jibia, nécora, "
    "centollo=centolla, bogavante, langostino, cigala, percebe, lobo marino, león marino, morsa, narval, beluga, cachalote, ballena "
    "azul, ballena jorobada=yubarta, tiburón blanco, tiburón martillo=pez martillo, tiburón ballena, pez globo, pez luna, "
    "anémona=anémona de mar, coral=corales, esponja=esponja de mar, pingüino, manatí, dugongo, nutria marina=nutria de mar=nutria, "
    "merluza, bacalao, salmón, boquerón, anchoa, lubina, dorada, rape, lenguado, rodaballo, mero, besugo, caballa, jurel, bonito, pez "
    "volador, barracuda, pez león, pez cirujano=Dory, pez ángel, pez loro, pez piedra, foca monje, elefante marino, krill, berberecho, "
    "navaja, vieira, zamburiña, caracola, lapa, bígaro, cangrejo ermitaño, quisquilla, carabinero, pepino de mar=holoturia, rémora, "
    "calamar gigante, congrio, arenque, marsopa, chipirón, pez abisal, tintorera, pez rata, salmonete, pargo, sargo, gallo, palometa, "
    "pez limón, pez vela, marlín, plancton=zooplancton",
 3: "tiburón tigre, tiburón toro, tiburón peregrino, tiburón nodriza, marrajo, cazón, pintarroja, mielga, angelote, raya eléctrica=pez "
    "torpedo=torpedo, pez sapo, pulpo de anillos azules, tortuga laúd, tortuga boba, tortuga verde, carey, serpiente marina, iguana "
    "marina, dragón de mar, lamprea, esturión, pez linterna, rape abisal, pez víbora, calderón, delfín mular, rorcual, ballena franca, "
    "ballena gris, zifio, foca leopardo, oso polar, pingüino emperador, carabela portuguesa, aguamala=aguaviva, pulpo dumbo, pulpo "
    "gigante, nautilo, argonauta, pota, cangrejo araña, buey de mar, santiaguiño, cigarra de mar, galera, ostra perlera, ostión, "
    "coquina, chirla, oreja de mar, gusano de fuego, gusano marino, nudibranquio, babosa de mar, liebre de mar, ofiura, lirio de "
    "mar=crinoideo, ascidia, gorgonia, cocodrilo marino=cocodrilo de agua salada, mújol=lisa, corvina, pez cofre, pez erizo, pez "
    "escorpión=cabracho, escorpena, rascacio, pez aguja=aguja, pez trompeta, pez murciélago, pez mandarín, pez de San Pedro=San Pedro, "
    "japuta, abadejo, eglefino, fletán=halibut, platija, solla, maruca, bacaladilla, faneca, chicharro, espadín, alacha, boga, chopa, "
    "salpa, oblada, dentón, breca, herrera, lecha, serviola, llampuga, atún rojo, bonito del norte, albacora, melva, estornino",
 4: "foca de Weddell, foca de Groenlandia, foca gris, foca común, foca peletera=lobo fino, leopardo marino, vaca marina de Steller, "
    "tiburón duende, tiburón anguila, tiburón de Groenlandia, tiburón megaboca, tiburón zorro, tiburón azul, tiburón mako, tiburón "
    "limón, tiburón de puntas negras, tiburón de arrecife, pez guitarra, pez sierra, quimera, celacanto, pez remo, rey de los arenques,"
    " pez dragón, pez hacha, pez ogro, pez pelícano, pez gota, isópodo gigante, cangrejo yeti, cangrejo de los cocoteros, cangrejo "
    "violinista, cangrejo azul, cangrejo real, langosta espinosa, langostino tigre, gamba roja, gamba blanca, camarón, copépodo, "
    "anfípodo, balano=bellota de mar, cirrípedo, sepiola, calamar vampiro, calamar colosal, pulpo mimo, calamar de Humboldt, avispa de "
    "mar, medusa inmortal, medusa luna, medusa huevo frito, ctenóforo, sifonóforo, pirosoma, gusano tubícola, gusano bobbit, esponja de"
    " cristal, coral cerebro, coral rojo, albatros, petrel, pardela, alcatraz, frailecillo, gaviota, cormorán, pelícano, charrán",
 5: "dátil de mar, nacra, caracol marino, cañadilla=murex, busano, caracol cono, cauri, quitón, bivalvo, gasterópodo, cefalópodo, "
    "crustáceo, equinodermo, cnidario, cetáceo, pinnípedo, sirénido, anguila, angula, pez napoleón, pez Picasso, pez emperador, pez "
    "mariposa, pez damisela, pez ballesta, gobio, blenio, budión, serrano, cabrilla, mero de roca, cherna, doncella, rubio",
},
"en_hotel": {
 1: "cama=camas, recepción, habitación=habitaciones, piscina, ascensor, recepcionista, toallas=toalla, baño=cuarto de baño, ducha, "
    "llave=llaves, tarjeta=tarjeta de la habitación, desayuno=desayuno buffet=buffet=bufé, restaurante, bar, minibar, televisión=tele, "
    "botones, almohada=almohadas",
 2: "armario, perchas=percha, caja fuerte, secador=secador de pelo, champú, gel, jabón=jaboncitos, albornoz, zapatillas, gorro de "
    "ducha, kit de costura, cepillo de dientes, pasta de dientes, crema, amenities, botella de agua=agua, cafetera, hervidor, tetera, "
    "nevera, aire acondicionado=aire, calefacción, cortinas, lámpara, mesita de noche=mesilla, escritorio, silla, sillón, sofá, espejo,"
    " teléfono, wifi, mando=mando a distancia, carta de almohadas, servicio de habitaciones=room service, menú=carta, cartel de no "
    "molestar=no molestar, pasillo=pasillos, escaleras, salida de emergencia, extintor, vestíbulo=hall=lobby, "
    "conserje=conserjería=concierge, portero, aparcacoches, aparcamiento=parking=garaje, gimnasio, spa, sauna, jacuzzi, baño turco, "
    "masajes=masaje, peluquería, tienda, tumbonas=hamacas, socorrista, animadores=animación, miniclub=club infantil, discoteca, salón, "
    "sala de reuniones, sala de conferencias=salón de eventos, terraza, azotea, jardín, camarera de pisos=camarera, limpieza, camarero,"
    " cocinero, chef, director, gerente, maletero, carro de equipaje=carrito, maletas=maleta, huéspedes=huésped=clientes, turistas, "
    "check-in, check-out, factura, folletos, mapa=mapa de la ciudad=plano, periódico, plancha, tabla de planchar, colchón, sábanas, "
    "edredón, manta=mantas, cojines, balcón, vistas, ventana, persianas, moqueta, alfombra, cuadros, flores, timbre, "
    "campanilla=campana, mostrador, cama de matrimonio, camas individuales, cuna, cama supletoria, suite, habitación doble, habitación "
    "individual, ropa de cama, papel higiénico, bañera, váter=wc, lavabo, bidé, papelera, enchufes, cargador, despertador, reloj, "
    "estrellas, piscina climatizada, piscina infantil, tobogán, pista de tenis, pádel, campo de golf=golf, pulsera=pulsera de todo "
    "incluido, todo incluido, media pensión, pensión completa, contraseña del wifi, máquina expendedora, máquina de hielo, cubitera, "
    "lavandería, tintorería, consigna, guardarropa, lámpara de araña, piano, pianista, barman, cócteles, cafetería, comedor, cocina, "
    "personal, seguridad, vigilante, cámaras de seguridad, mantenimiento, puerta giratoria, hoja de reclamaciones=hojas de "
    "reclamaciones, bombones=chocolatina, cisne de toallas, detector de humo, número de habitación, plantas, sombrillas, chiringuito",
 3: "libro de registro, datáfono, cajero, snacks, adaptador, aspersores, ascensorista, gobernanta, jefe de recepción, recepción 24 "
    "horas, auditor de noche, relaciones públicas, sumiller, maître, mozo de equipajes, mozo, valet, mayordomo, kids club, "
    "espectáculo=show nocturno, karaoke, bingo, aquagym, zumba, minidisco, toallas de piscina, tarjeta de toallas, buffet libre, "
    "desayuno continental, desayuno incluido, late check-out, early check-in, upgrade, tasa turística, propina, reserva, overbooking, "
    "plano de evacuación, alarma de incendios, botiquín, dosificadores, kit de afeitado, cuchilla de afeitar, peine, gorro, "
    "bastoncillos, lima de uñas, limpiazapatos=betún, calzador, toallitas, pañuelos, cápsulas de café, sobres de azúcar, galletas, "
    "fruta de bienvenida, cava de bienvenida, carta de bienvenida, colgador de puerta, mirilla, cadena de la puerta, cerrojo, "
    "tarjetero, interruptor de tarjeta, termostato, ventilador, radiador, carta de minibar, excursiones, alquiler de coches, alquiler "
    "de bicis, traslado al aeropuerto=transfer, shuttle, autobús del hotel, taxi, libro de quejas, encuesta de satisfacción, Biblia, "
    "salón de belleza, manicura, peluquero, masajista, entrenador personal, monitor, sala de juegos, billar, futbolín, ping-pong, "
    "biblioteca, sala de lectura, capilla, salón de baile, terraza chill out, rooftop, bar de la piscina, piscina cubierta, solárium, "
    "hidromasaje, circuito termal, vestuarios, taquillas, ducha de la piscina",
 4: "office, almacén, lencería, sala de calderas, cuarto de máquinas, montacargas, ascensor de servicio, entrada de servicio, escalera "
    "de servicio, cámara frigorífica, economato, comedor de personal, centralita, telefonista, jefe de cocina, jefe de sala, night "
    "auditor, guest relations, front desk, habitación adaptada, habitaciones comunicadas, cama king size, cama queen size, sofá cama, "
    "galán de noche, portamaletas, banqueta de maletas, kit de bienvenida, servicio de cobertura=turndown, menú de almohadas, almohada "
    "viscoelástica, chocolate en la almohada, felpudo, cartel de prohibido fumar, cenicero, rociadores, luz de emergencia",
 5: "congreso, convención, boda, banquete, luna de miel, despedida de soltero, viaje de fin de curso, Imserso",
},
})

MANO.update({
"forma_robar": {
 1: "robar=robo=robos=steal, mangar=mangue=mangoneo de cosas, birlar, chorizar=chorizo=chorizos=chorizada, afanar, hurtar=hurto, sisar=sisa, "
    "quitar, levantar=levantar la cartera, trincar, atracar=atraco=atracos, desvalijar, saquear=saqueo, pillar=pillaje",
 2: "soplar, rapiñar=rapiña, pispar, choricear=choriceo, ratear=rateo, limpiar=dejar limpio, desplumar=dejar desplumado, asaltar=asalto, "
    "sustraer=sustracción, apropiarse=apropiarse de algo=apropiación, estafar=estafa, timar=timo, quedarse con algo=quedarse con, llevarse=llevarse algo, "
    "volar=me lo han volado, dar el palo=dar un palo=pegar un palo, coger sin permiso=coger sin pedir=coger prestado, tomar prestado=tomar prestado sin "
    "permiso, desfalcar=desfalco, malversar=malversación, expoliar=expolio, despojar=despojo, usurpar=usurpación, piratear=pirateo, plagiar=plagio, "
    "carterista=hacer de carterista, ladrón=ladrona=ser un ladrón, mangui=manguis, choriza, ratero=ser un ratero, desplumar a alguien, pelar=dejar pelado, "
    "atracar a mano armada=robar a mano armada=atraco a mano armada, mano larga=tener la mano larga=tener las manos largas, meter la mano=meter mano, "
    "meter la mano en la caja=meter la mano en la caja registradora, hacer un simpa=simpa=irse sin pagar, escamotear=escamoteo",
 3: "arramblar=arramblar con todo, guindar, apandar, defraudar=fraude, esquilmar, despojar de, desposeer, tirón=dar el tirón=tironero, "
    "dar un golpe=golpe=dar el golpe, hacer un butrón=butrón=butroneros, alunizar=alunizaje=hacer un alunizaje, tener las uñas largas=ser largo de uñas="
    "largo de uñas=uñas largas, tener los dedos largos, ser un chorizo, ser un caco=caco=cacos, ladronzuelo, chorizar la cartera, robar la cartera, "
    "hurtar en tiendas=hurto en tiendas, mechera=mecheros=hacer de mechera, descuidero=hacer el descuido, timo de la estampita, "
    "dar el cambiazo=cambiazo, hacer el cambiazo, bandolero=bandolerismo, pirata=piratería, saqueador, robar el bolso, carterear, "
    "llevárselo calentito, llevárselo muerto, levantarle a alguien algo, mangar en el súper, cleptomanía=cleptómano, robar guante blanco=guante blanco="
    "ladrón de guante blanco",
 4: "pulir, distraer=distraer fondos, garbear, afanar la cartera, ratonear, sisear, desvalijar una casa, atracar un banco, piratería informática, "
    "hackear=hackeo, phishing, timo del tocomocho=tocomocho, trile=trilero=trileros, sirla=sirlero=dar un sirlazo, dar el palo a alguien, birlar la cartera, "
    "abigeato, cuatrerismo=cuatrero, peculado, cohecho, desfalcar fondos, latrocinio, depredar=depredación, expoliación, "
    "cortar bolsas=cortabolsas, apropiación indebida, hurto famélico",
 5: "trincar la pasta, mangueo, choricero, afanador, rata=ser una rata, hacer un mangue, garduña=garduño, caco de barrio, "
    "ratería, rapar, rapacería, chorar=chorear, randa, gato=gatear",
},
"tiene_pedales": {
 1: "bicicleta=bici=bicis=bicicletas=bike, coche=coches=automóvil=carro, piano=pianos, triciclo, hidropedal=patín de pedales=patín acuático="
    "patín=patines de pedales=velomar=barca de pedales=barquita de pedales, cubo de basura=cubo de la basura=papelera=cubo de pedal=papelera de pedal="
    "basura, bicicleta estática=bici estática=estática, máquina de coser, elíptica=bicicleta elíptica, batería=batería de música, moto=motocicleta="
    "motos, órgano, camión, autobús=bus, tractor",
 2: "furgoneta, kart=karts=go-kart, coche de pedales, coche de autoescuela=autoescuela=coche de doble mando, arpa, órgano de iglesia, armonio=harmonio, "
    "piano de cola, piano vertical, piano digital=piano eléctrico, teclado=teclado electrónico, pedalera=pedal de efectos=pedal de guitarra=pedales de "
    "guitarra=guitarra eléctrica, timbales, vibráfono, bombo, charles=hi-hat, tándem, monociclo, bici de montaña=mountain bike=bicicleta de montaña="
    "BTT, bicicleta de carretera=bici de carretera, BMX, bici eléctrica=bicicleta eléctrica, bicicleta de spinning=spinning=bici de spinning, "
    "bicitaxi=rickshaw, cuadriciclo de pedales=cuadriciclo, kayak de pedales, avión, avioneta, helicóptero, excavadora, carretilla elevadora=toro=fenwick, "
    "quad, volante de videojuegos=volante con pedales=simulador de conducción=simulador, contenedor=contenedor de basura=contenedores, "
    "stepper, pedaleador=pedalier=mini bicicleta estática, rueca, torno de alfarero=torno, telar, sillón de dentista=dentista, silla de peluquería="
    "sillón de peluquero=silla de barbero, cama de hospital, carrito de bebé=carrito=cochecito, coche de juguete de pedales, triciclo de bebé",
 3: "máquina de coser antigua=Singer, afilador=bicicleta del afilador, pianola, celesta, campanas tubulares, pedal steel=pedal steel guitar, órgano "
    "Hammond=Hammond, batería electrónica, sintetizador, piano de juguete, timbal, máquina de tatuar, grifo de pedal=lavabo de pedal, dispensador de "
    "gel de pedal=dispensador de gel=dispensador de pedal, inflador de pie=bomba de pie=hinchador de pie, fuelle de pie=fuelle, camilla=camilla "
    "hidráulica, torno de dentista, autobús urbano, tranvía, metro, tren, camioneta, todoterreno, ambulancia, taxi, limusina, kart de pedales, "
    "bicicleta de paseo, bicicleta plegable, bicicleta urbana, bicicleta de BiciMAD=BiciMAD=Bicing=bici pública, velomóvil, triciclo de carga, "
    "bicicleta de reparto, bici de equilibrio, máquina de remo, bicicleta reclinada=bici reclinada, handbike, barca, patinete de pedales, "
    "coche de choque=coches de choque, coches de choque de feria, autos de choque, coche teledirigido, tractor de pedales=tractor de juguete, "
    "fresadora, torno industrial, prensa, guillotina de papel, máquina de soldar, troqueladora",
 4: "pedal de bombo=doble pedal, pedal de sustain, pedal de expresión, pedal wah-wah=wah-wah, pedal de volumen, looper, pedal de amplificador, "
    "pedal de transcripción, dictáfono de pedal, máquina de coser industrial, overlock=remalladora, máquina de bordar, máquina de escribir de pie, "
    "telar de pedales, telar manual, rueca de pedal, torno de pie, piedra de afilar de pedal, muela de afilar, fragua, lagar mecánico, "
    "noria de pedales, bomba de agua de pedal, desgranadora, trilladora, cosechadora, segadora, carro de golf, cortacésped tractor=tractor cortacésped, "
    "carretilla, transpaleta, grúa, retroexcavadora, apisonadora, motoniveladora, dumper, barredora, quitanieves, camión de bomberos, autocar, "
    "furgón, cabeza tractora, tráiler, simulador de vuelo, cabina de avión, avión de combate, planeador=velero, ultraligero, autogiro, "
    "submarino de pedales, dirigible de pedales, avión de pedales, triciclo para adultos, silla de ruedas de pedales, sillón de podólogo, "
    "mesa de quirófano, camilla de masaje, sillón de tatuaje, sillón reclinable de dentista, cubo de fregar con escurridor de pedal, fuente de "
    "agua de pedal, cubo higiénico, cubo de pañales, contenedor de reciclaje, papelera de baño, pedal de máquina de coser",
 5: "clavecín de pedales, piano de pedales=pedalier de piano, arpa de pedales, timbal de pedal, órgano positivo, armónica de pedal, bajo de pedales, "
    "Moog Taurus, theremín de pedal, wurlitzer, piano Rhodes=Rhodes, vocoder, fonógrafo de pedal, linotipia, minerva, imprenta de pedal, "
    "torno de joyero, pulidora, esmeril de pedal, bicicleta de afilador, molino de pedal, desnatadora, mantequera de pedal",
},
"cancion_bisbal": {
 1: "Ave María=Ave Maria, Bulería=Buleria=Bulerías, Corazón latino, Oye el boom=El boom, Lloraré las penas, Dígale, Mi princesa, Torre de Babel, "
    "Esclavo de sus besos, Silencio, Diez mil maneras=10.000 maneras=10000 maneras, Escondidos, Si tú la quieres, Me derrumbo",
 2: "Quién me iba a decir, Cómo olvidar, Soldado de papel, Premonición, Sin mirar atrás, Camina y ven, Desde el día que te fuiste, Al andar, "
    "Doy la vida, A partir de hoy, Tú y yo",
 3: "No amanece, Esta ausencia",
},
"personaje_padrefamilia": {
 1: "Peter=Peter Griffin=Peter Grifin=el padre=Griffin, Lois=Lois Griffin=la madre, Meg=Meg Griffin, Chris=Chris Griffin, Stewie=Stewie Griffin="
    "el bebé=bebé, Brian=Brian Griffin=el perro, Quagmire=Glenn Quagmire=Glen Quagmire, Cleveland=Cleveland Brown, Joe=Joe Swanson=el policía="
    "el paralítico, Herbert=el viejo Herbert=el viejo verde",
 2: "Bonnie=Bonnie Swanson, Mort=Mort Goldman, Neil=Neil Goldman, Carter=Carter Pewterschmidt, Barbara=Barbara Pewterschmidt=Babs, Adam West=Mayor West="
    "alcalde West=el alcalde, Tom Tucker, Diane Simmons, Joyce Kinney, Ollie Williams=Ollie, Tricia Takanawa, Dr. Hartman=doctor Hartman=Elmer "
    "Hartman=el médico, Consuela, Ernie=el pollo=el pollo gigante=pollo gigante=Ernie el pollo gigante, Rupert=el osito=el oso de peluche=osito de Stewie, "
    "la Muerte=Muerte=Death, Seamus, Jerome, Bruce, Opie, Angela, Vinny, Jillian, Kevin=Kevin Swanson, Susie=Susie Swanson, Cleveland Jr.=Cleveland "
    "Junior, Rallo=Rallo Tubbs, Donna=Donna Tubbs, Roberta, Loretta=Loretta Brown, Thelma=Thelma Griffin, Francis=Francis Griffin, el mono malvado="
    "mono malvado=mono malo=el mono del armario, Jesús, Dios, James Woods, Connie=Connie D'Amico, Horace, Carol=Carol Pewterschmidt, Jake Tucker",
 3: "Mickey McFinnigan, Patrick=Patrick Pewterschmidt, Ida=Ida Quagmire, Brenda=Brenda Quagmire, Jasper, Bertram, Fouad, Mr. Washee Washee="
    "señor Washee Washee, director Shepherd=Shepherd, Dylan=Dylan Flannigan, Nate Griffin, "
    "Greased-up Deaf Guy=el sordo engrasado, Buzz Killington, Mortimer, Muriel Goldman=Muriel",
},
"ciudad_canarias": {
 1: "Las Palmas de Gran Canaria=Las Palmas=Palmas, Santa Cruz de Tenerife=Santa Cruz, San Cristóbal de La Laguna=La Laguna=Laguna, Arrecife, "
    "Puerto del Rosario, Maspalomas, Puerto de la Cruz, Los Cristianos, Corralejo, Adeje=Costa Adeje, Arona, Telde, Playa del Inglés, "
    "Santa Cruz de La Palma, Los Llanos de Aridane=Los Llanos, Valverde, San Sebastián de La Gomera=San Sebastián",
 2: "Santa Lucía de Tirajana=Santa Lucía, San Bartolomé de Tirajana=San Bartolomé, Arucas, Ingenio, Agüimes, Gáldar, Mogán, Puerto de Mogán, "
    "Santa María de Guía=Guía, Teror, Valsequillo de Gran Canaria=Valsequillo, Vega de San Mateo=San Mateo, Moya, Firgas, Santa Brígida, "
    "La Aldea de San Nicolás=La Aldea=San Nicolás de Tolentino, Valleseco, Artenara, Tejeda, Agaete, La Orotava=Orotava, Granadilla de Abona="
    "Granadilla, Los Realejos, Candelaria, Tacoronte, Icod de los Vinos=Icod, Güímar, Santiago del Teide, El Rosario, Tegueste, Guía de Isora, "
    "San Miguel de Abona=San Miguel, La Matanza de Acentejo=La Matanza, La Victoria de Acentejo=La Victoria, Santa Úrsula, El Sauzal, Los Silos, "
    "Buenavista del Norte=Buenavista, Garachico, El Tanque, La Guancha, San Juan de la Rambla, Fasnia, Arico, Arafo, Vilaflor=Vilaflor de Chasna, "
    "Teguise, Costa Teguise, Tías, Yaiza, Tinajo, Haría, Playa Blanca, Puerto del Carmen, La Oliva, Pájara, Tuineje, Antigua, Betancuria, "
    "Morro Jable, Caleta de Fuste, El Paso, Tazacorte, Breña Alta, Breña Baja, Villa de Mazo=Mazo, Fuencaliente=Fuencaliente de La Palma, Tijarafe, "
    "Puntagorda, Garafía, Barlovento, San Andrés y Sauces=Los Sauces, Puntallana, Valle Gran Rey, Vallehermoso, Hermigua, Agulo, Alajeró, "
    "Frontera, El Pinar=El Pinar de El Hierro, Playa de las Américas=Las Américas, Los Gigantes, El Médano, Puerto Rico, Vecindario, "
    "Caleta de Sebo, Costa Calma, Gran Tarajal, El Cotillo, Arguineguín, San Agustín, Meloneras",
 3: "Puerto de Santiago, Las Galletas, Callao Salvaje, Playa Paraíso, Alcalá, Playa San Juan, Tamaimo, Chío, Bajamar, Punta del Hidalgo, "
    "Tejina, Taco, La Cuesta, Tabaiba, Radazul, Igueste de San Andrés=Igueste, San Andrés, Taganana, Valle de Guerra, "
    "Guamasa, Mesa del Mar, La Caleta, El Puertito, Golf del Sur, Costa del Silencio, Los Abrigos, "
    "Poris de Abona, El Porís, San Isidro, Chimiche, Las Chafiras, Guaza, Cabo Blanco, Valle San Lorenzo, Armeñime, La Caleta de Adeje, "
    "Arinaga, Cruce de Arinaga, Jinámar, Tamaraceite, Tafira, Tafira Alta, La Isleta, Melenara, Pozo Izquierdo, Fataga, Puerto de las Nieves, "
    "Sardina, Sardina del Norte, Taurito, Patalavaca, Playa del Cura, Tauro, Bahía Feliz, Juan Grande, Castillo del Romeral, Carrizal, "
    "Cruce de Sardina, El Doctoral, Fontanales, San Felipe, Bañaderos, Cardones, El Risco, "
    "Famara=Caleta de Famara, La Santa, Órzola, Arrieta, Punta Mujeres, Mala, Guatiza, Nazaret, Tahíche, Mácher, Uga, Femés, El Golfo, "
    "Playa Honda, Playa Quemada, Mozaga, Tao, Lajares, Villaverde, Tindaya, Tefía, Tiscamanita, Las Playas, Ajuy, La Pared, "
    "Majanicho, Parque Holandés, Tarajalejo, Giniginámar, Puerto Naos, La Bombilla, Todoque, Tajuya, Los Cancajos, "
    "Puerto de Tazacorte, Las Indias, Los Canarios, La Restinga, Tamaduste, Las Puntas, Sabinosa, Isora, San Andrés del Hierro, "
    "Playa Santiago=Playa de Santiago, La Calera, Vueltas, Chipude, Las Hayas, Arure, Erese, Mocanal",
 4: "Las Caletillas, Tabaiba Baja, Barranco Hondo, Igueste de Candelaria, Araya, El Escobonal, Lomo de Arico, El Río, Las Eras, Abades, "
    "Tajao, Santa Bárbara, Erjos, Las Manchas, Masca, El Palmar, Las Portelas, Tierra del Trigo, Ruigómez, "
    "San José de los Llanos, Tamaide, Tijoco, Fañabé, Taucho, Ifonche, La Escalona, Charco del Pino, Aldea Blanca, "
    "Chayofa, La Camella, Valle de Arriba, Aguamansa, La Florida, Benijos, La Perdoma, Icod el Alto, Palo Blanco, San Juan del Reparo, "
    "La Montañeta, Genovés, Buen Paso, El Amparo, Agua García, El Ortigal, La Esperanza, Las Mercedes, Llano del Moro, Santa María del Mar, "
    "Ojos de Garza, Lomo Magullo, Tenoya, El Pagador, San Andrés de Arucas, Cuesta de Silva, El Palmital, Guayadeque, "
    "Temisas, Sorrueda, El Tablero, Ayagaures, Soria, Veneguera, Tasarte, Tasartico, Cueva Grande, "
    "Las Lagunetas, La Atalaya, Pino Santo, Monte Lentiscal, Tinamar, Valle de Agaete, El Hornillo, "
    "Juncalillo, Morro Besudo, Caleta de Caballo, Mancha Blanca, Tiagua, Soo, Muñique, La Vegueta, Conil, "
    "Los Valles, Tabayesco, Máguez, Ye, Los Pocillos, Puerto Calero, Las Breñas, Charco del Palo, El Cuchillo, Guinate, "
    "Valles de Ortega, Agua de Bueyes, Vega de Río Palmas, Toto, Cardón, Pozo Negro, Triquivijate, Casillas del Ángel, Tetir, La Asomada, "
    "Esquinzo, Butihondo, Cofete, El Time, Las Tricias, Santo Domingo de Garafía, Franceses, Mirca, "
    "Tigalate, Las Manchas de La Palma, Jedey, Tiguerorte, Guarazoca, Echedo, Tigaday, El Golfo de El Hierro, Taibique, "
    "Las Rosas, El Cercado, Alojera, Tazo, Taguluche, Imada, Benchijigua, Chejelipes",
},
"animal_bosque": {
 1: "ciervo=ciervos=venado=venados=cierva, jabalí=jabalíes=jabalí salvaje, zorro=zorros=zorra=raposo, lobo=lobos=loba, oso=osos=osa, ardilla=ardillas, "
    "búho=búhos, conejo=conejos, liebre=liebres, lechuza=lechuzas, pájaro carpintero=pájaros carpinteros=pito, corzo=corzos, erizo=erizos, "
    "tejón=tejones, mapache=mapaches, alce=alces",
 2: "lince=linces=lince ibérico, gineta, garduña, marta, comadreja, armiño, gamo=gamos, rebeco=sarrio=gamuza, cabra montés=cabra montesa=muflón, "
    "urogallo, mochuelo, cárabo, autillo, búho real, azor, gavilán, águila=águilas, halcón, cuervo=cuervos, arrendajo, petirrojo, mirlo, herrerillo, "
    "carbonero, pinzón, ruiseñor, cuco, paloma torcaz=torcaz, tórtola, perdiz, faisán, becada=chocha, víbora, culebra, serpiente=serpientes, "
    "lagartija, lagarto, salamandra, tritón, sapo, rana, ciervo volante, escarabajo, hormiga=hormigas, mariposa, abeja, avispa, araña, caracol, "
    "babosa, lombriz=gusano=lombriz de tierra, mosquito, garrapata, murciélago, topo, musaraña, lirón, ratón=ratón de campo, rata, reno, caribú, bisonte, oso pardo, "
    "oso negro, puma, gato montés, glotón, castor, nutria, visón, hurón, mofeta, zarigüeya, coyote, pájaro=pájaros, ave=aves, insecto=insectos, "
    "panda=oso panda, koala, ciervo rojo, ardilla roja, ardilla gris, lobo ibérico, buitre, milano, ratonero, gato salvaje, cabra",
 3: "ciervo de cola blanca, uapití, wapití, alce europeo, uro, bisonte europeo, oso grizzly=grizzly, lobo gris, zorro rojo, "
    "zorro ártico, tejón americano, puercoespín, armadillo, ardilla voladora, ardilla listada=chipmunk, marmota, lirón careto, lirón gris, "
    "turón, marta cibelina, meloncillo, gato montés europeo, lince boreal, lince rojo, pico picapinos=picapinos, pito real, pico menor, "
    "pito negro, trepador azul, agateador, reyezuelo, chochín, mosquitero, curruca, oropéndola, abubilla, verderón, jilguero, piquituerto, "
    "camachuelo, zorzal, estornino, picogordo, carbonero garrapinos, herrerillo capuchino, mito, cárabo común, búho chico, lechuza común, "
    "chotacabras, águila calzada, águila culebrera, busardo ratonero, halcón abejero, alcotán, cernícalo, milano negro, milano real, cigüeña negra, "
    "grulla, víbora hocicuda, víbora áspid, culebra de escalera, culebra lisa, eslizón, lución, lagarto ocelado, lagarto verde, salamandra común, "
    "tritón jaspeado, sapo partero, rana bermeja, ranita de San Antonio, escarabajo pelotero, escarabajo rinoceronte, luciérnaga, mantis, "
    "saltamontes, grillo, cigarra, ciempiés, milpiés, cochinilla, procesionaria, mariposa monarca, polilla, carcoma, termita, tábano, mosca, "
    "avispón, abejorro, tarántula, escorpión=alacrán, sanguijuela, ácaro, ciervo almizclero, corzo siberiano, jabato, rayón, lobezno, osezno, "
    "cervatillo=cervatillo Bambi, gazapo, ardilla común",
 4: "desmán ibérico=desmán, almizclera, musgaño, musarañita, rata de agua, topillo, ratón de bosque=ratón leonado, ratón espiguero, ratilla nival, "
    "murciélago de bosque, nóctulo, orejudo, barbastela, ardilla de Kaibab, ardilla de Abert, tamia, okapi, tapir, pecarí, ocelote, jaguar, "
    "margay, cuscús, petauro, wombat, kiwi, kakapo, lirebird=ave lira, urogallo cantábrico, grévol, lagópodo, perdiz pardilla, "
    "arcea, torcecuello, pico mediano, pico dorsiblanco, pito cano, cárabo lapón, búho de Tengmalm=mochuelo boreal, cárabo uralense, "
    "azor común, gavilán común, águila imperial, buitre negro, alimoche, quebrantahuesos, cuervo grande, corneja, grajilla, rabilargo, "
    "urraca, papamoscas, colirrojo, petirrojo europeo, ruiseñor común, mirlo capiblanco, zorzal charlo, zorzal común, pinzón vulgar, "
    "pinzón real, lúgano, verdecillo, escribano, acentor, reyezuelo listado, cuco común, críalo, rana patilarga, sapo corredor, tritón "
    "alpino, tritón palmeado, salamandra rabilarga, eslizón tridáctilo, víbora de Seoane, culebra de collar, culebra viperina, coronela, "
    "ciervo volante europeo, escarabajo longicornio=capricornio, rosalia alpina, escarabajo enterrador, mariposa isabelina, hormiga roja, "
    "hormiga carpintera, avispa velutina=avispa asiática, garrapata de bosque",
 5: "gato montés escocés, lince ibérico de Doñana, oso cantábrico, oso pardo cantábrico, lobo de Yellowstone, ciervo de Sika, ciervo del "
    "padre David, sambar, muntíaco, corzo europeo, alce americano, caribú de bosque, bisonte de bosque, castor europeo, nutria europea, visón "
    "europeo, visón americano, turón europeo, marta de los pinos, marta pescadora, glotón europeo, mapache cangrejero, coatí, kinkajú, "
    "gato de Geoffroy, kodkod, huemul, pudú, monito del monte, chingue, huiña",
},
"en_feria": {
 1: "noria, coches de choque=coche de choque=autos de choque=coches chocones=los coches de choque=autos locos=choque, tómbola=tómbolas, algodón de azúcar="
    "algodón dulce=algodón, churros=churro=churrería=churrerías, montaña rusa, casetas=caseta, tiovivo=carrusel=caballitos=tiovivos, "
    "manzana de caramelo=manzanas de caramelo=manzana caramelizada, atracciones=atracción=cacharritos=cacharros=los cacharritos, puestos=puesto, "
    "tiro al blanco=caseta de tiro=tiro=tiro con escopeta=escopetas=escopetilla=barraca de tiro, peluches=peluche, globos=globo, luces=alumbrado="
    "farolillos=farolillo, feriantes=feriante, gofres=gofre, música",
 2: "barca vikinga=barco pirata=barco vikingo=barca=barco, saltamontes, látigo, olla=la olla, pulpo, tren de la bruja=el tren de la bruja=bruja, "
    "tren fantasma=pasaje del terror=casa del terror=casa encantada=casa de los fantasmas=pasaje del miedo, casa de los espejos=laberinto de espejos=espejos, "
    "gusano loco=gusano, canguro, toro mecánico, camas elásticas=cama elástica=camas saltarinas, castillo hinchable=hinchables=castillo, "
    "pesca de patitos=patitos=pesca el pato=pesca de patos=los patitos, máquina de gancho=gancho=grúa de peluches=máquina de peluches=gruas, "
    "rifa=rifas, papeletas=boletos, premio=premios, bingo, chocolate con churros, porras, buñuelos, crepes=crepe, palomitas, frutos secos, "
    "garrapiñadas=almendras garrapiñadas=almendras, turrón, nubes, chucherías=gominolas=chuches=golosinas, perritos calientes=perrito caliente, "
    "hamburguesas, pinchos morunos, bocadillos, pulpo a la feira, cerveza, rebujito, manzanilla, fino, sidra, refrescos, portada, sevillanas, "
    "traje de flamenca=traje de gitana=vestido de flamenca=trajes de flamenca, mantón, flores, caballos, coches de caballos=enganches, "
    "calle del infierno, tacitas=tazas giratorias=tazas, sillas voladoras=voladoras=columpios voladores=las sillas, tren infantil=trenecito, "
    "ponis, dardos, globos con dardos, latas=derribar latas=tirar latas, canasta=tiro a canasta, martillo=máquina de fuerza=fuerza, "
    "máquina de boxeo=boxeo, fuegos artificiales, verbena, orquesta, charanga, gente, niños, colas, tickets=fichas=entradas, "
    "megáfono=micrófono=animador=locutor, kebab, cocos=coco, helados=helado, pistachos, pipas, regaliz, piruletas, caramelos, "
    "piñata, barracas=barraca, caravanas, generadores, feria de abril, toros=corrida de toros, ganado, vacas, cabezudos=gigantes y cabezudos",
 3: "ratón vacilón, Ranger, Top Spin, Booster, Kamikaze, Twister, Extasis, Tagada, Super Looping, caída libre=torre de caída=torre, "
    "sillas giratorias, avioncitos, tractores, motos, coches de bomberos, barco de piratas, cochecitos, coches chocones infantiles, "
    "laberinto, casa loca, tobogán=tobogán gigante, pista americana, karts, scalextric gigante, simulador, realidad virtual, "
    "tiro con arco, tiro de anillas=anillas=aros, tiro con pelotas=pelotas, ruleta, tragaperras, máquinas recreativas=recreativos, "
    "bolas de agua=bolas acuáticas, piscina de bolas, toro bravo, globo aerostático, paseo en burro, puesto de algodón, "
    "puesto de juguetes, puesto de bisutería, puesto de baratijas, pulseras luminosas, palos luminosos=varitas de luz, espadas de luz, "
    "pistolas de agua, coronas, diademas, sombreros, caretas=máscaras, peces=pez de colores=pez en bolsa, tortugas, pajaritos, "
    "cartón de bingo, bombo, papeletas de la tómbola, chiringuito, barra, food trucks, raciones, calamares, sardinas, gambas, mejillones, "
    "patatas fritas, patatas asadas, maíz=mazorca, castañas, pan de feria, rosquillas, rosquillas del santo, mantecados, polvorones, "
    "turrón de Jijona, turrón blando, coquitos, nueces, avellanas, cacahuetes, mojama, alcahuete, palodú=palo dulce, "
    "farolillos de papel, guirnaldas, bombillas, banderines, albero, real, el real de la feria, carpas=carpa, tablao, tablado, escenario, "
    "concierto, actuación, castañuelas, guitarra, rumbas, peñas, charangas, cohetes, petardos, traca, mascletà, pregón, reina de las fiestas, "
    "damas, procesión, misa, romería, cabalgata, desfile, carrozas, caballistas, amazonas, jinetes, mulas, burros, ferias de ganado, "
    "concurso de ganado, tractores antiguos, maquinaria agrícola, artesanía, mercadillo, libros",
 4: "tirolina, rocódromo, puenting, zorbing, globo cautivo, noria gigante, montaña rusa infantil, olla loca, pulpo loco, dragón, platillo volante, "
    "cadenas, Matterhorn, la sartén, el tagadá=tagadá, el Surf, Saltamontes gigante, Vaivén, La Barca, el Martillo, Mixer, Polyp=pulpo, "
    "Waltzer, Break Dance=Breakdance, Ola, Ratón loco, minimontaña, Dragón infantil, cochecitos de pedales, ponis mecánicos, caballitos de madera, "
    "órgano de feria, organillo, organillero, chotis, chulapos, chulapas, pasodoble, pañuelo, gallinejas, entresijos, zarajos, morcilla, "
    "barquillos=barquillero, cucuruchos, piña colada, mojito, tinto de verano, vino, chupitos, rebujito en jarra, jarra, manzanilla de Sanlúcar, "
    "pescaíto frito, adobo, tortilla, montaditos, papas aliñás, gazpacho, salmorejo, jamón, queso, caracoles, cabrillas, berberechos, "
    "pulpo, empanada, churrasco, panceta, chorizo criollo, choripán, morcilla de Burgos, botillo, bocata de calamares, oreja, torreznos, "
    "tómbola de Cáritas, sorteo, jamón de premio, cestas de Navidad, muñecas chochonas=chochona, llaveros, imanes, pulseras, collares, "
    "abanicos, peinetas, flor de flamenca, pendientes de flamenca, zapatos de flamenca, botines, sombrero cordobés, traje corto, "
    "botas camperas, calesas, coches de caballos de paseo, caballos enjaezados, landó, coche de punto, alumbraíto, prueba del alumbrado, "
    "día del pescaíto, lunes del pescaíto",
 5: "barraca de feria, feria de muestras, IFEMA, recinto ferial, carpa de la peña, caseta municipal, caseta de distrito, caseta privada, "
    "caseta familiar, pase de caseta, salida de caseta, portada de feria, calle Juan Belmonte, calle del Infierno de Sevilla, muñeca de feria, "
    "títeres, marionetas, guiñol, cuentacuentos, mago=magia, payaso=payasos, malabaristas, zancudos, faquir, mujer barbuda, hombre bala, "
    "hombre más fuerte, adivina=pitonisa=tarot, fotomatón, caricaturista, retratista, tatuajes de henna=henna, trenzas=trencitas, "
    "pintacaras, globoflexia",
},
})

MANO.update({
"forma_pelea": {
 1: "pelea=peleas=pelearse=pelear, bronca=broncas, riña=riñas=reñir, discusión=discusiones=discutir, lío=lios=líos, follón=follones, jaleo, "
    "pique=piques=picarse, enfrentamiento=enfrentarse, conflicto, guerra, lucha=luchar, mamporros=mamporro, "
    "tortas=tortazos=tortazo=torta=hostias=ostias=leches=castañas=castaña",
 2: "trifulca, gresca, reyerta, pelotera, tángana=tangana, camorra=armar camorra, refriega, escaramuza, rifirrafe, zapatiesta, marimorena=la marimorena, "
    "batalla, combate, contienda, altercado, disputa, roce=roces, enganchada=engancharse, agarrada=agarrarse, encontronazo, choque, "
    "trompadas=trompada, puñetazos=puñetazo, golpes, paliza, somanta=somanta de palos, zurra, tunda, galletas=galleta, "
    "bofetadas=bofetón=guantazo=guantazos=sopapo=sopapos, collejas, cristo=el cristo=montar un cristo, pollo=montar un pollo, "
    "tomate=hay tomate, movida, mal rollo, rencilla=rencillas, cisco=montar un cisco, cirio=montar un cirio, "
    "belén=montar un belén, pifostio, cacao, bulla, alboroto, tumulto, polémica",
 3: "zipizape, tollina, guirigay, pendencia, trapatiesta, tiberio, bochinche, zafarrancho, sarracina, cachetina, cachetada, leñazo, piña=piñas, "
    "ensalada de hostias=ensalada de tortas, estopa=dar estopa, cera=dar cera, jarabe de palo, palos=a palos, toma y daca, dimes y diretes, "
    "encontrón, duelo, controversia, desencuentro, cruce de palabras, intercambio de golpes, batalla campal, pelea de gallos, pelea callejera, "
    "querella, desavenencia, enemistad, motín, revuelta, gallos=pelea de gallitos, se armó la gorda=armarse la gorda=la gorda, "
    "se lio parda=liarse parda=la de Dios=la de Dios es Cristo, la de San Quintín=se armó la de San Quintín, trompazo, hostiazo=ostiazo, "
    "repaso, mano de hostias, a hostia limpia, a tortas, a puñetazos, agarrarse de los pelos, pique de gallos, cacao maravillao",
 4: "rebumbio, pugna, porfía, liza, lid, brega, litigio, pleito, hostilidad, beligerancia, agarrón, empujones=empellones, trompis, mojicones=mojicón, "
    "coscorrones=coscorrón, capones=capón, guantada, morrada, trastazo, pescozón=pescozones, puñadas, merienda de negros, rebatiña, "
    "arrebatiña, pajarraca, gazapera, chamusquina, cisma, cruce de insultos, careo, contencioso, pugilato, cuerpo a cuerpo, lance",
 5: "batahola=bataola, quimera, tracamundana, escandalera, trapisonda, zurribanda, zaragata, tremolina, jarana, sampablera, conflagración, "
    "desafío, reto, lance de honor, combate singular, batalla dialéctica, guerra fría, rifirrafe dialéctico, "
    "cuestión de honor, gresca padre, zurriagazo, varapalo",
},
"tiene_cadena": {
 1: "bicicleta=bici=bicis=bicicletas, collar=collares, reloj de bolsillo, colgante=colgantes, ancla=anclas, motosierra, moto=motocicleta=motos, "
    "puerta=cadena de la puerta, columpio=columpios, perro=perros, pulsera=pulseras, candado=candados, váter=cisterna=wc=inodoro, "
    "preso=presos=prisionero=prisioneros, esposas, grilletes",
 2: "cadena de seguridad, tobillera, cepo, barco=barcos, grúa=grúas, polea, coche con cadenas=cadenas de nieve=cadenas para la nieve, "
    "tanque=tanques, excavadora, bulldozer, oruga, ascensor, montacargas, puente levadizo, rastrillo, llavero=llaveros, cordón de gafas=gafas, "
    "medalla, crucifijo, cruz, rosario, escapulario, reloj de pared, reloj de cuco, lámpara de techo=lámpara, lámpara de araña=araña, candelabro, "
    "tapón del lavabo=tapón de la bañera=tapón, persiana, estor, ventilador de techo, fantasma=fantasmas, rapero=raperos, bolso=bolsos, "
    "cartera, cinturón, monedero, bote, velero, yate, tándem, triciclo, montaña rusa, telesilla, telesquí, remonte, cinta transportadora, "
    "bisutería, reloj, cadena de oro, gargantilla, esclava, tobillera de cadena, valla, verja, portón, cancela, barrera, parking=aparcamiento, "
    "pozo, campana, molino, noria, cosechadora, motocultor, tractor de cadenas, quitanieves, máquina pisanieves=pisanieves, "
    "cadena de radio=cadena SER=Cadena SER=COPE=Cadena COPE, cadena de televisión, cadena de hoteles, cadena de restaurantes, cadena de tiendas, "
    "cadena de supermercados, cadena de montaje, cadena de frío, cadena alimentaria=cadena trófica, ADN, cadena montañosa=cordillera, "
    "cadena de música=equipo de música, cadena perpetua, carta en cadena=cadena de WhatsApp=cadena de mensajes, reacción en cadena, cadena humana",
 3: "Marley=fantasma de Marley=Jacob Marley, Cuento de Navidad, Prometeo, Andrómeda, Ghost Rider=el Motorista Fantasma, Mr. T, Kratos, Scorpion, "
    "Cerbero, Fenrir, galeote=galeotes, galera=galeras, esclavo=esclavos, cadena de mando, cadena de distribución, cadena de suministro, "
    "cadena de bloques=blockchain, Bitcoin, criptomoneda, cadena de caracteres=string, cadena de favores, molécula, polímero, proteína, "
    "hidrocarburo, cadena carbonada, ancla de barco, molinete, cabrestante, polipasto, aparejo, puente colgante, pasarela, poste=postes, bolardo, "
    "desbrozadora, cadena de transmisión, motor de coche=motor, cadena de distribución del motor, piñón, plato, cambio de bici, desviador, "
    "engranaje, reloj de torre, reloj de pesas, reloj de péndulo, incensario=botafumeiro, cubo del pozo, mazmorra=calabozo, cota de malla, "
    "armadura, mangual, maza de cadena, nunchaku, bola de demolición, bola y cadena=bola de hierro, cadena de cintura, cartera de motero, "
    "punk=punkis, heavy, motero=moteros, Hells Angels, perro guardián, perro atado, mastín, collar de pinchos, Cadena 100, Cadena Dial, King Kong, "
    "Gulliver, El Conde de Montecristo, El fantasma de Canterville, ganchillo=cadeneta=punto de cadeneta",
 4: "cadena de agrimensor, cadena de rodillos, cassette, catalina, transmisión, carillón, campanario, lámpara de aceite, noria de agua, "
    "rastrillo de castillo, potro de tortura, kusarigama, chakram, piercing de cadena, Odín, Loki, Gleipnir, Hércules, Sansón, "
    "Prometeo encadenado, cadena de custodia, cadena de valor, cadena respiratoria, cadena polipeptídica, anticuerpo, inmunoglobulina, ARN, "
    "Cadena de favores (película), The Chain, eslinga, cáncamo, mosquetón, cadena de fondeo, "
    "escobén, boya, palanquín, retenida, cadena de oxidación, cadena de Markov",
 5: "aparejo diferencial, trócola, winche=torno, grillete de amarre, cadena de amarre, muerto de fondeo, cadena de Gunter, cadena ligera, "
    "cadena pesada, Duff McKagan, cadena de agrimensura, cuerda de presos, cuerda de galeotes, cadenote",
},
"cancion_madonna": {
 1: "Like a Virgin=Like a Virgen, Like a Prayer, Vogue, Material Girl, La Isla Bonita=Isla Bonita, Frozen, Hung Up, Papa Don't Preach, Holiday, Into the Groove, "
    "Music, 4 Minutes=Four Minutes=4 minutos, Don't Cry for Me Argentina=No llores por mí Argentina, Ray of Light",
 2: "Give It 2 Me, Express Yourself, Justify My Love, Erotica, Take a Bow, Secret, Sorry, Jump, Get Together, Celebration, Who's That Girl, "
    "True Blue, Open Your Heart, Live to Tell, Cherish, Crazy for You, Borderline, Lucky Star, Dress You Up, Angel, Burning Up, Everybody, "
    "Die Another Day, American Life, Hollywood, Me Against the Music, Beautiful Stranger, American Pie, Don't Tell Me, "
    "What It Feels Like for a Girl, The Power of Good-Bye=The Power of Goodbye, Nothing Really Matters, Rain, Bedtime Story, Human Nature, "
    "You'll See, Medellín, Living for Love, Ghosttown, Bitch I'm Madonna, Girl Gone Wild, Give Me All Your Luvin', Masterpiece, Revolver, "
    "Causing a Commotion, Hanky Panky, This Used to Be My Playground, Deeper and Deeper, Fever, I'll Remember, Oh Father, Dear Jessie, "
    "Keep It Together, Rescue Me, Spotlight, Gambler, Physical Attraction",
 3: "Bad Girl, Bye Bye Baby, One More Chance, Love Don't Live Here Anymore, You Must Love Me, Another Suitcase in Another Hall, "
    "Drowned World/Substitute for Love=Drowned World, Love Profusion, Nothing Fails, Miles Away, Turn Up the Radio, Crave, I Rise, Future, "
    "Skin, Candy Shop, Like It or Not, Forbidden Love, Push, Isaac, Let It Will Be, How High, Beat Goes On, "
    "She's Not Me, Devil Wouldn't Recognize You, Dance 2night, Spanish Lesson, Heartbeat, Superstar, Gang Bang, I Don't Give A, Unapologetic Bitch, "
    "Holy Water, Iconic, Joan of Arc, Rebel Heart, Dark Ballet, God Control, Batuka, Killers Who Are Partying, Crazy, Faz Gostoso, Bitch I'm Loca",
 4: "Where's the Party, Shoo-Bee-Doo, Over and Over, Stay, Think of Me, I Know It, Ain't No Big Deal, Jimmy Jimmy, "
    "White Heat, Till Death Do Us Part, Love Song, Act of Contrition, Promise to Try, Spanish Eyes, "
    "Sooner or Later, Thief of Hearts, Waiting, Survival, Sanctuary, Inside of Me, Words, "
    "Why's It So Hard, In This Life, Impressive Instant, Runaway Lover, Amazing, Paradise (Not for Me), Mer Girl, Swim, "
    "Little Star, Sky Fits Heaven, To Have and Not to Hold, Candy Perfume Girl, Shanti/Ashtangi=Shanti, "
    "Nobody Knows Me, Mother and Father, X-Static Process, Easy Ride, Intervention",
 5: "Supernatural, Up Down Suite, Get Stupid, Incredible, "
    "Voices, Body Shop, Hold Tight, Wash All Over Me, Best Friend, Inside Out, Messiah, Graffiti Heart, Borrowed Time, Beautiful Scars, "
    "Veni Vidi Vici, HeartBreakCity, Addicted, Love Spent, I'm Addicted, B-Day Song, "
    "Extreme Occident, Looking for Mercy, Come Alive",
},
"personaje_onepiece": {
 1: "Luffy=Monkey D. Luffy=Monkey D Luffy=Luffi=Monkey D Luffy, Zoro=Roronoa Zoro=Zorro, Nami, Usopp=Usop, Sanji=Vinsmoke Sanji, Chopper=Tony Tony Chopper, "
    "Robin=Nico Robin, Franky=Franki, Brook=Brooke, Ace=Portgas D. Ace=Portgas D Ace, Shanks=Shanks el Pelirrojo, Jinbe=Jimbei=Jinbei",
 2: "Sabo, Garp=Monkey D. Garp=Monkey D Garp, Dragon=Monkey D. Dragon=Monkey D Dragon, Barbablanca=Edward Newgate=Whitebeard, "
    "Barbanegra=Marshall D. Teach=Marshall D Teach=Teach=Blackbeard, Kaido, Big Mom=Charlotte Linlin, Doflamingo=Donquixote Doflamingo, "
    "Crocodile=Sir Crocodile, Mihawk=Dracule Mihawk=Ojos de Halcón, Boa Hancock=Hancock, Buggy=Buggy el Payaso, Arlong, Kuro, Don Krieg=Krieg, "
    "Enel=Eneru, Lucci=Rob Lucci, Gecko Moria=Moria, Kizaru=Borsalino, Akainu=Sakazuki, Aokiji=Kuzan, Sengoku, Smoker, Tashigi, Coby=Koby, Helmeppo, "
    "Vivi=Nefertari Vivi, Kaya, Zeff, Nojiko, Bellemere, Law=Trafalgar Law=Trafalgar D. Water Law, Kid=Eustass Kid, Bon Clay=Mr. 2=Mr 2=Bon Kurei, "
    "Ivankov=Emporio Ivankov, Magellan, Rayleigh=Silvers Rayleigh, Marco=Marco el Fénix, Yamato, Oden=Kozuki Oden, Katakuri=Charlotte Katakuri, "
    "Vegapunk, Imu=Im-sama, Kuma=Bartholomew Kuma, Perona, Laboon, Carrot, Momonosuke=Momo=Kozuki Momonosuke, Hiyori, Kin'emon=Kinemon, Kiku, "
    "Koala, Bartolomeo, Cavendish, Rebecca, Fujitora=Issho, Ryokugyu=Aramaki, Kobra=Nefertari Cobra, Pell, Chaka, Hiluluk=Dr. , "
    "Kureha, Wapol, Shirahoshi, Neptune, Hody Jones=Hody, Caesar Clown=Caesar, Monet, Vergo, Sugar, Trebol, Diamante, Pica, "
    "Gol D. Roger=Gol D Roger=Gold Roger=Roger, Makino, Dadan, Uta, Pudding=Charlotte Pudding, Capone Bege=Bege, Jewelry Bonney=Bonney, Killer, "
    "Hawkins=Basil Hawkins, Drake=X Drake, Apoo=Scratchmen Apoo, Urouge, Bepo, Pedro, Wanda, Nekomamushi, Inuarashi, Zunesha, King, Queen, Jack, "
    "Orochi=Kurozumi Orochi, Kanjuro=Kurozumi Kanjuro, Raizo, Denjiro, Ashura Doji, Kawamatsu, Izo=Izou, Tama=O-Tama, Toki, Corazón=Rosinante=Donquixote Rosinante",
 3: "Kuina, Johnny, Yosaku, Morgan=Capitán Morgan, Alvida, Mohji, Cabaji, Richie, Gin, Pearl, Patty, Carne, Hatchan=Hachi, Kuroobi, Chuu, "
    "Nezumi, Genzo, Mr. 1=Daz Bones, Mr. 3=Galdino, Miss Goldenweek, Miss Valentine, Mr. 5, Miss Doublefinger=Paula, Miss All Sunday, "
    "Dalton, Lapins, Crocus, Ohm, Satori, Shura, Gedatsu, Gan Fall, Pierre, Conis, Pagaya, Wyper, Aisa, "
    "Noland=Montblanc Noland, Cricket=Montblanc Cricket, Bellamy, Foxy, Porche, Hamburg, Kalifa, Kaku, Jabra, Blueno, Fukurou, Kumadori, "
    "Spandam, Iceburg, Paulie, Tom, Kokoro, Chimney, Gonbe, Absalom, Hogback, Cindry=Victoria Cindry, Ryuma, Oars, Duval, Shakky, Camie, Pappag, "
    "Sentomaru, Marguerite, Nyon=Gloriosa, Sandersonia, Marigold, Hannyabal, Shiryu, Inazuma, Squard, Jozu, Vista, Thatch, Atmos, Haruta, "
    "Tsuru, Momonga, Onigumo, Dalmatian, Doberman, Strawberry, Fisher Tiger, Otohime, Vander Decken=Decken, Fukaboshi, Ryuboshi, Manboshi, "
    "Den, Wadatsumi, Megalo, Smiley, Brownbeard, Mocha, Señor Pink=Senor Pink, Machvise, Dellinger, Baby 5, Buffalo, Gladius, Lao G, "
    "Riku=Riku Dold, Viola, Kyros=Soldado de juguete, Leo, Mansherry, Ideo, Abdullah, Jeet, Orlumbus, Hajrudin, Sai, Elizabello, Chinjao, "
    "Gatz, Bastille, Kong, Hack, Belo Betty, Morley, Karasu, Lindbergh, Smoothie=Charlotte Smoothie, Cracker=Charlotte Cracker, Oven=Charlotte Oven, Daifuku=Charlotte Daifuku, Perospero=Charlotte Perospero, Brulee, Mont-d'Or, "
    "Prometheus, Zeus, Napoleon, Tamago, Pekoms, Vito, Gotti, Chiffon, Lola, Judge=Vinsmoke Judge, Reiju=Vinsmoke Reiju, Ichiji, Niji, Yonji, "
    "Sora, Shirley, Sukiyaki=Kozuki Sukiyaki",
 4: "Shiki=Shiki el León Dorado, Rocks=Rocks D. Xebec=Xebec, Saturn=Jaygarcia Saturn, Mars, Warcury, Nusjuro, Ju Peter, Garling Figarland=Garling, "
    "Shamrock, Lilith, Edison, Pythagoras, Atlas, York, Stussy, S-Hawk, S-Shark, S-Bear, S-Snake, Dorry, Brogy, Vasco Shot, "
    "Lafitte=Laffitte, Doc Q, Stronger, Van Augur, Avalo Pizarro, Catarina Devon, San Juan Wolf, Burgess=Jesus Burgess, "
    "Hina, Fullbody, Jango=Django, Sham, Buchi, Gaimon, Heat, Wire, Penguin, Shachi, Jean Bart, Yokozuna, Sodom, Gomorrah, "
    "Higuma, Woop Slap, Pandaman, Hyogoro, Shinobu, Yasuie, Kyoshiro, Fukurokuju, Holdem, Speed, "
    "Who's-Who, Black Maria, Sasaki, Ulti, Page One, Kurozumi Higurashi, Kurozumi Semimaru, Gyukimaru, Bao Huang, Ginny, Emet, Spandine, "
    "Gorosei=Cinco Ancianos=Five Elders, Kerville, Seraphim",
 5: "Kumashi, Tararan, Minotaurus, Sadi=Sadi-chan, Saldeath, Domino, Basilisk, Blugori, Bluejam, Porchemy, Zeo, Daruma, Ikaros Much, Hyouzou, "
    "Dosun, Hammond, Morgans, Funkfreed, Hattori, Tonjit, Shelly, Gion, "
    "Charlotte Flampe=Flampe, Charlotte Galette=Galette, Streusen, Bobbin, "
    "Mr. 4, Miss Merry Christmas, Mr. 7, Miss Father's Day, Lassoo, Mr. 9, Miss Monday, Mr. 13, Miss Friday, Igaram=Mr. 8, Miss Wednesday, "
    "Kalgara, Mousse, Kashii, Shimotsuki Ushimaru=Ushimaru, Shimotsuki Koushirou=Koshiro, "
    "Tenguyama Hitetsu=Hitetsu, Komurasaki, Ashura, Lucky Roux=Lucky Roo, Yasopp, Benn Beckman=Ben Beckman, "
    "Rockstar, Bonk Punch, Monster, Hongo, Limejuice, Building Snake, Howling Gab",
},
"ciudad_murcia": {
 1: "Murcia, Cartagena, Lorca, Águilas, Mazarrón, La Manga=La Manga del Mar Menor, Caravaca de la Cruz=Caravaca, Yecla, Jumilla, Molina de Segura=Molina, Los Alcázares, "
    "San Javier, San Pedro del Pinatar, Cieza, Totana, Alcantarilla",
 2: "Torre-Pacheco=Torre Pacheco, Alhama de Murcia=Alhama, Mula, Bullas, Calasparra, Moratalla, Cehegín, Archena, Abarán, Blanca, Ricote, Ojós, "
    "Ulea, Villanueva del Río Segura=Villanueva del Segura, Fortuna, Abanilla, Santomera, Beniel, Las Torres de Cotillas, Alguazas, Lorquí, Ceutí, Librilla, Fuente Álamo, "
    "La Unión, Puerto Lumbreras, Aledo, Pliego, Albudeite, Campos del Río, Cabo de Palos, Puerto de Mazarrón, Bolnuevo, Lo Pagán, "
    "Santiago de la Ribera, Portmán, El Palmar, Espinardo, Algezares, La Alberca, Beniaján, Los Urrutias, Los Nietos, Mar de Cristal, "
    "Calnegre, Isla Plana, La Azohía, El Algar, Islas Menores, Playa Honda, Bahía de Mazarrón, Calabardina, Cope, Isla del Fraile",
 3: "Torreagüera, Sangonera la Verde=Sangonera, Sangonera la Seca, Santo Ángel, El Raal, Zarandona, Patiño, Sucina, Gea y Truyols, Avileses, Corvera, "
    "Baños de Mula, El Niño de Mula, Barinas, El Esparragal, Cañada Hermosa, Javalí Viejo, La Ñora, Guadalupe, Puente Tocinos, "
    "Monteagudo, Cobatillas, Churra, Cabezo de Torres, Llano de Brujas, Alquerías, Los Ramos, Valladolises, Lobosillo, Baños y Mendigo, "
    "Los Dolores, Los Martínez del Puerto, Jerónimo y Avileses, Era Alta, Nonduermas, La Raya, Rincón de Seca, Puebla de Soto, Aljucer, El Puntal, "
    "Santa Lucía, Los Garres, San José de la Vega, Zeneta, Rincón de Beniscornia, Balsicas, Roldán, Dolores de Pacheco, El Jimenado, Lo Ferro, "
    "La Puebla, El Mirador, Pozo Aledo, Los Narejos, Santa Rosalía, El Mojón, El Carmolí, Los Belones, Llano del Beal, "
    "Alumbres, Escombreras, La Aljorra, Pozo Estrecho, La Palma, El Albujón, Miranda, Canteras, Tallante, "
    "Perín, Galifa, Molinos Marfagones, Los Puertos, El Portús, Cala Cortina, Atamaría, Calblanque, "
    "Tercia, Purias, La Hoya, Marchena, Zarcilla de Ramos, La Paca, Avilés, Doña Inés, Coy, La Parroquia, Almendricos, Ramonete, Puntas de Calnegre, "
    "Garrobillo, Cuesta de Gos, Pastrana, Leiva, Ifre, Cañada de Gallego, Majada, Las Palas, Cuevas de Reyllo, "
    "Balsapintada",
 4: "La Copa de Bullas=La Copa, Cañada de la Cruz, Archivel, Barranda, Benablón, Singla, El Moralejo, Inazares, Benizar, "
    "Otos, Mazuza, Campo de San Juan, El Sabinar, Valentín, Canara, Almudema, La Encarnación, "
    "Zarzadilla de Totana, Paretón, El Raiguero, Lébor, Gebas, Fuente Librilla, Yéchar, "
    "El Llano de Molina, La Ribera de Molina, Fenazar, Torrealta, Los Valientes, Raspay, "
    "Fuente del Pino, Las Encebras, Cañada del Trigo, Ascoy, Navares, "
    "Fuente Caputa, Casas Nuevas, Macisvenda, El Cantón, Gilico, Valle de Ricote, El Berro, Morata, "
    "El Siscar, La Matanza",
 5: "La Arboleja, San Ginés, Zaraiche, "
    "Góñar, Cazalla, Tébar, Lo Poyo, Torrecilla, "
    "Hinojar, La Escucha, Aguaderas, Campillo, Fuensanta",
},
"animal_desierto": {
 1: "camello=camellos, dromedario=dromedarios, escorpión=escorpiones=alacrán=alacranes, serpiente=serpientes, lagarto=lagartos, "
    "zorro del desierto=fénec=fennec=feneco, suricato=suricatos=suricata, buitre=buitres, coyote=coyotes, serpiente de cascabel=cascabel, "
    "iguana, cobra, tarántula, correcaminos",
 2: "víbora=víboras, víbora cornuda=víbora del desierto, lagartija, monstruo de Gila, tortuga del desierto=tortuga, jerbo=jerbos=gerbo, jerboa, "
    "rata canguro=ratón canguro, escarabajo pelotero=escarabajo, hormiga=hormigas, araña, saltamontes, langosta=langosta del desierto, "
    "órix=orix=órice, addax, gacela=gacelas, dingo, canguro, emú, avestruz, hiena, chacal, caracal=lince del desierto, gato de las arenas=gato del desierto, "
    "demonio espinoso=moloch=diablo espinoso, varano, búho=búho enano, mochuelo de madriguera=lechuza de madriguera, halcón, águila, liebre, "
    "liebre del desierto, ardilla terrestre, pecarí, puma, lince rojo, armadillo, mofeta, zorro, perro de la pradera, cabra montés, íbice, "
    "cabra, oveja, burro=asno, caballo, mustang, cuervo, paloma, ganga, chotacabras, cucaracha, termita=termitas, mosca, avispa, ciempiés, "
    "eslizón, salamanquesa=gecko=geco, camaleón, cobra egipcia, áspid, cerasta, víbora de arena, crótalo cornudo, mamba, pitón",
 3: "gacela dorcas=dorcas, gacela dama, órix de cimitarra, órix de Arabia, órix del Cabo=gemsbok, springbok, impala, kudú, antílope, "
    "berrendo, borrego cimarrón, muflón, arruí=muflón del Atlas, cabra del Sinaí, íbice de Nubia, onagro, asno salvaje, kiang, caballo de Przewalski, "
    "camello bactriano, llama, guanaco, vicuña, alpaca, zorro kit, zorro veloz, zorro de Rüppell, zorro pálido, zorro del Tíbet, "
    "chacal dorado, lobo árabe, licaón, guepardo, guepardo del Sahara, leopardo árabe, león, leopardo de las nieves, manul=gato de Pallas, "
    "jaguarundi, ocelote, gato montés, mangosta, tejón de la miel=ratel, cerdo hormiguero, oso hormiguero, armadillo de nueve bandas, "
    "jabalí, puercoespín, erizo del desierto=erizo orejudo, erizo, musaraña, topo dorado, rata topo desnuda=rata topo, gundi, ardilla de tierra, "
    "jerbillo=gerbillo, ratón de abazones, ratón espinoso, marmota, liebre de cola negra, conejo de rabo blanco, tuco-tuco, mara, vizcacha, "
    "murciélago, murciélago orejudo, bilby, canguro rojo, wallaby, wombat, ualabí, uromastyx=lagarto de cola espinosa, "
    "chuckwalla, lagarto cornudo, lagarto de collar, iguana del desierto, varano del desierto, varano de Gould=goanna, "
    "lagarto de arena, pez de arena=escinco=scincus, lagartija colirroja, lagartija del desierto, gecko leopardo, gecko de cola gruesa, "
    "gecko de la arena, crótalo=sidewinder, serpiente de cascabel diamante, serpiente rey, culebra, culebra de herradura, culebra bastarda, boa de arena, "
    "taipán del interior=taipán, víbora de las pirámides, víbora bufadora, cobra escupidora, cobra real, "
    "tortuga de espolones, tortuga leopardo, galápago, escorpión amarillo, escorpión de cola gorda, escorpión emperador, escorpión amarillo de Palestina, "
    "solífugo=araña camello, araña lobo, viuda negra, tarántula del desierto, escarabajo de Namib, escarabajo tenebriónido, escarabajo sagrado, "
    "hormiga plateada, hormiga cosechadora, hormiga melífera, grillo, mantis, abeja, mosca tsetsé, "
    "correcaminos grande, avutarda, hubara, ganga ortega, ganga ibérica, alcaraván, corredor sahariano, alondra, camachuelo trompetero, "
    "collalba, chotacabras pardo, búho real del desierto, mochuelo, cárabo, halcón borní, halcón peregrino, cernícalo, águila real, quebrantahuesos, "
    "alimoche, buitre leonado, buitre negro, cóndor, zopilote, codorniz, faisán, colibrí, "
    "cucarachero, carpintero de Gila, ñandú",
 4: "zorrillo, zorrillo manchado, pecarí de collar, jabalina, berrendo de Sonora, borrego de Dall, ciervo mulo, venado bura, "
    "hiena rayada, hiena parda, chacal de lomo negro, lobo etíope, perro jíbaro, "
    "rata del desierto, rata canguro gigante, ratón de cactus, ratón saltarín, ratón de bolsillo, ardilla antílope, ardilla de cola redonda, "
    "jerbo egipcio, jerbo de orejas largas, jerbo pigmeo, gerbillo de Mongolia, jird, rata de arena gorda, damán=damán de El Cabo, "
    "cerdo hormiguero africano, pangolín, mulgara, kowari, ratón marsupial, topo marsupial, numbat, equidna, canguro gris, "
    "camello salvaje, chinchilla, degú, vizcacha de la sierra, "
    "zorro culpeo, zorro gris, zorro chilla, gato andino, lagarto monitor, lagartija de franjas, iguana espinosa, "
    "lagarto de cola de látigo, cachorón, "
    "abejaruco, abubilla, curruca, collalba negra, alcaudón, cuervo de cola corta, cuervo desertícola, gorrión del desierto, "
    "carraca, lechuza, búho chico, codorniz de Gambel, colín de California, "
    "chachalaca, caracara, gavilán de Harris=aguililla de Harris=halcón de Harris, aguilucho, ratonero=busardo, águila esteparia, águila culebrera",
 5: "rata de abazones, ratón saltarín de Ord, ratón de bolsillo del desierto, jerbo de cinco dedos, jerbo de tres dedos, "
    "dipodómido, heterómido, gundi del Atlas, ardilla de tierra de Berbería=ardilla moruna, "
    "lagarto de Bosc, lagartija de Duméril, acantodáctilo, camaleón de Namaqua, gecko de Namib, víbora de Peringuey, "
    "víbora cornuda del Sahara, víbora de Avicena, cobra de Arabia, culebra de Montpellier, serpiente de cascabel de Mojave=mojave, "
    "serpiente coralillo, coralillo, tortuga mora, tortuga sulcata, "
    "escorpión negro, escorpión de corteza de Arizona, Androctonus, Leiurus, Buthus, Hadrurus, tarántula Aphonopelma, tarántula rubia de Arizona, "
    "escarabajo Stenocara, escarabajo de niebla, hormiga Cataglyphis, "
    "avispa caza tarántulas=avispa halcón de tarántula",
},
"en_parque": {
 1: "columpio=columpios, tobogán=toboganes, banco=bancos, fuente=fuentes, árbol=árboles, césped=hierba=pasto, palomas=paloma, flores=flor, "
    "arenero=arena, niños=niño, perros=perro, papelera=papeleras, balancín=balancines, farola=farolas, estanque, patos=pato, caminos=camino=senderos",
 2: "tirolina, rocódromo, castillo, red de cuerdas=redes, laberinto, tiovivo, pista de patinaje, skatepark=skate park=pista de skate, "
    "pista de baloncesto=canasta=canastas, pista de fútbol=porterías=portería, mesa de ping pong=ping pong=mesa de pimpón, merendero, mesas=mesa, "
    "barbacoa, quiosco=kiosco, kiosko de helados=heladería=helados, carrito de helados, globos, globero, chuches, gusanitos, pipas, bicicletas=bici=bicis, "
    "patinetes=patinete, patines, triciclos, carrito de bebé=carritos=cochecitos=carro de bebé, abuelos=abuelo, madres, padres, niñera, "
    "pájaros=pájaro, gorriones=gorrión, ardillas=ardilla, cotorras=cotorra=cotorras argentinas, cisnes=cisne, peces=pez=carpas, tortugas=tortuga, "
    "gatos=gato, hormigas, mosquitos, gaviotas, mirlo, urracas=urraca, setos=seto, arbustos=arbusto, rosales=rosal=rosas, parterre=parterres, "
    "lago=laguna, barcas=barca=botes=bote, puente=puentes, cascada, estatua=estatuas, monumento, glorieta, pérgola, templete, cenador, "
    "jardines=jardín, jardinero=jardineros, aspersores=aspersor, manguera, hojas, piñas, bellotas, castañas, cagadas de perro=caca de perro=cacas=cacas de perro, "
    "pipican=pipi can=pipi-can, zona canina, aparatos de gimnasia=máquinas de ejercicio=gimnasio al aire libre=circuito biosaludable=aparatos para mayores, "
    "corredores=runners=gente corriendo, deportistas, parejas, novios, picnic=pícnic, mantas=manta, botellón, chavales, carril bici, "
    "vallas=valla, puertas=verja=verjas, cartel=carteles, señales, aseos=baños=wc=servicios, fuente de agua potable=fuente para beber, "
    "bebedero=bebederos, sombra=sombras, gente, cámaras, guardas=guarda=guarda del parque, policía, vigilante, cometa=cometas, pelota=balón, frisbee=frisbi, "
    "tobogán gigante, colchoneta, suelo de caucho=suelo blando, muelles=caballito de muelle=animales de muelle, casita=casitas, sube y baja=subibaja",
 3: "rueda giratoria, carrusel de mano, telaraña, pirámide de cuerdas, puente colgante, tubo=túneles=túnel, barras=barras de mono=pasamanos, "
    "anillas, escalera de cuerda, tronco=troncos, rocas=piedras, caseta de juegos, juegos infantiles=zona infantil=parque infantil, "
    "bancos de madera, estanque de patos, embarcadero, alquiler de barcas, invernadero, rosaleda, jardín botánico, jardín japonés, "
    "huerto urbano=huertos, umbráculo, fuente ornamental, chorros de agua, fuentes cibernéticas, fuente de los deseos=moneditas, "
    "reloj de flores, reloj de sol, kiosco de música=templete de música, auditorio, escenario, teatro de títeres=títeres=guiñol, "
    "cuentacuentos, mercadillo, feria del libro, puestos, food truck, terraza, cafetería, bar, chiringuito, restaurante, quiosco de prensa, "
    "baloncesto, petanca=pista de petanca, ajedrez gigante, mesa de ajedrez, tablero de ajedrez, gente haciendo yoga=yoga, taichí=tai chi, "
    "patinadores, ciclistas, paseantes, gente leyendo, vendedor de globos, mimos=mimo, estatuas humanas, músicos callejeros=músico, "
    "acordeonista, pompas de jabón=pompero, retratista, caricaturista, mendigo, palomero, gente dando de comer a las palomas, pan para los patos, "
    "camino de tierra, grava, gravilla, tierra, barro, charcos, hojas secas, setas, musgo, malas hierbas, tréboles, margaritas, dientes de león, "
    "pinos=pino, plátanos de sombra=plátano, chopos=chopo, olmos, castaños de Indias=castaño, sauce llorón=sauce, cedro, ciprés, palmera=palmeras, "
    "magnolio, acacia, robles, encinas, jacarandas, naranjos, olivo, bambú, hiedra, nidos, nido de cotorras, carboneros, petirrojos, "
    "abubillas, patos mandarines, ocas, gansos, garzas, pavos reales=pavo real, conejos, erizos, ratas, lagartijas, mariposas, abejas, "
    "libélulas, caracoles, babosas, lombrices, grillos, cigarras, colillas, basura, latas, contenedores, ceniceros, aparcabicis, "
    "estación de BiciMAD=bicis de alquiler, mapa del parque, panel informativo, normas del parque, horario, valla del parque infantil",
 4: "Alameda, Palacio de Cristal, Rosaleda del Retiro, Ángel Caído=estatua del Ángel Caído, monumento a Alfonso XII, "
    "Casita del Pescador, Jardín del Capricho, zoo, "
    "Gruta, cueva artificial, ruinas, templo de Debod=Debod, observatorio, faro, mirador, colina=cerro, ladera, pradera, explanada, "
    "anfiteatro, pabellón, palacete, casa del guarda, vivero, centro de interpretación, aula de naturaleza, área de picnic, área recreativa, "
    "circuito de footing, pista de atletismo, frontón, pista de pádel, campo de minigolf, muelle, pista de hielo, belén municipal, "
    "luces de Navidad, cabalgata, verbena, fiestas del barrio, conciertos, cine de verano, botellódromo, "
    "candados del amor, nombres grabados en los árboles=corazones grabados, pintadas=grafitis, bancos rotos, columpio roto, escondite, "
    "pilla pilla, rayuela=tejo, comba, peonza, chapas, canicas, cromos, tazos, bocadillo, merienda",
 5: "alcorque=alcorques, tutor=tutores de árboles, banco de forja, adoquines, bordillo, mojón, pilona, bolardos, alcantarilla, imbornal, "
    "arqueta, boca de riego, hidrante, riego por goteo, xeriscape=xerojardín, topiaria, bonsáis, parterres de boj=boj, carrizo, nenúfares, "
    "espadañas, juncos, lentejas de agua, ranas, galápagos de Florida, galápago leproso, carpas koi, gambusias, cangrejo americano, "
    "colirrojo tizón, verdecillo, jilguero, verderón, estornino, mirlo común, cotorra de Kramer, zorzal, herrerillo, agateador, picapinos, "
    "pito real, lirón, murciélagos, cajas nido, hotel de insectos, comedero de pájaros, bebedero de pájaros, compostera, punto limpio",
},
})

MANO.update({
"forma_loco": {
 1: "loco=locos=loca=locura, chalado=chalao=chalada, pirado=pirao=pirada, chiflado=chiflao=chiflada, majara=majareta, zumbado=zumbao=zumbada, "
    "tarado=tarao=tarada, colgado=colgao=colgada, ido=ida=se le ha ido, como una cabra=está como una cabra=más loco que una cabra, "
    "como una regadera=está como una regadera, demente, perturbado=perturbada, desequilibrado=desequilibrada",
 2: "como una chota=está como una chota, como un cencerro=está como un cencerro, le falta un tornillo=falta un tornillo=le faltan tornillos, "
    "se le va la olla=se le fue la olla=ido de la olla=se le ha ido la olla=irse la olla, se le va la pinza=se le ha ido la pinza=ido de la pinza=pinza, "
    "mal de la cabeza=está mal de la cabeza, mal de la azotea=está mal de la azotea, tocado del ala=tocado=tocada, "
    "loco de atar, loco de remate, lunático=lunática, trastornado=trastornada, desquiciado=desquiciada, enajenado=enajenada, "
    "psicópata=psicopata=sicópata, maníaco=maniaco, paranoico=paranoica, psicótico=psicótica, sonado=sonada, grillado=grillao=grillada, flipado=flipao, "
    "perder la cabeza=ha perdido la cabeza=perdió la cabeza, perder la chaveta=ha perdido la chaveta=chaveta, perder el juicio=ha perdido el juicio, "
    "perder la razón, perder los papeles, fatal de lo suyo=está fatal de lo suyo=mal de lo suyo, "
    "loco perdido, loquito=loquita, cabra loca, cucú=está cucú, tararí=está tararí, tarumba, chalupa=está chalupa, "
    "mochales, ido de la cabeza, se le cruzan los cables=se le ha cruzado el cable=cruzársele los cables, "
    "pájaros en la cabeza=tiene pájaros en la cabeza, cabeza loca, descerebrado, neura, histérico=histérica, "
    "esquizofrénico=esquizo, enfermo mental, insano=insana, loco del coño",
 3: "orate, alienado, chota, tronado=tronao, trastocado, desnortado, se le va la bola=ido de la bola, "
    "para que lo encierren=está para que lo encierren=para encerrarlo, carne de manicomio=manicomio=frenopático=psiquiátrico, "
    "le patina el embrague=patina el embrague, le falta un hervor, le falta una tuerca, tiene los cables cruzados=cables cruzados, "
    "más loco que un cencerro, más loco que una chota, más loco que las cabras, maniático=maniática, obseso, excéntrico=excéntrica, "
    "estrafalario, extravagante, rarito=raro, friki, kamikaze, temerario, cabra, mal de la chola=chola, mal del tarro=tocado del tarro=se le ha ido el tarro, "
    "tocado de la cabeza, perder la olla, perder el norte, enloquecido=enloquecer=enloquecido perdido, enajenación mental, demencia, "
    "locuelo=locuela, alelado, chiflado perdido, majareta perdido, pirado perdido, zumbado perdido, chalado perdido, "
    "tornillo flojo=tener un tornillo flojo=tiene un tornillo flojo, guillado=guillao, venado=le ha dado el venao=venao, rayado=rayao, "
    "perder la cordura, perder el sentido, perder la brújula, sin juicio, desvariar=desvaría, delirante, alucinado, cabeza de chorlito, "
    "fundido=se le ha fundido un plomo=se le han fundido los plomos, mente perturbada, insensato",
 4: "vesánico, mal de la sesera=sesera=tocado de la sesera, perder el oremus=oremus, guilladura, atolondrado, aturullado, "
    "le falta un verano, chiflado de atar, energúmeno, monomaníaco, esquizoide, lunático perdido, mente calenturienta, "
    "tocado por la luna, loco de los cojones, loca del coño, colgado de la vida, ido de olla, malito de la cabeza, sonado del todo, "
    "chalado de remate, pirado de remate, se le ha quemado un fusible, se le ha ido la chaveta, se le ha ido la cabeza, "
    "cruzado de cables, chungo de la cabeza, desatado, desbocado, frenético",
 5: "vesania, orate de remate, insano de mente, trastornado mental, perturbado mental, desequilibrado mental, loco de la cabeza, "
    "loco de la vida, lunatico de remate, chalaura, chaladura, chifladura, majadería, locura transitoria, enajenación transitoria, "
    "tocado de la chaveta, ido del tarro, ido de la chaveta, pirado de la olla, pirada de olla, zumbado de la cabeza, mal de la olla",
},
"tiene_bolsillos": {
 1: "pantalón=pantalones=pantalón vaquero=vaqueros=tejanos=jeans, chaqueta=chaquetas, abrigo=abrigos, mochila=mochilas, bolso=bolsos, "
    "cazadora=chupa, chaleco=chalecos, camisa=camisas, sudadera=sudaderas, canguro=canguros, bata=batas, delantal=mandil, "
    "americana=chaqueta de traje=traje, chándal=chandal, falda, vestido",
 2: "pijama, albornoz, gabardina, parka, anorak, plumífero=plumas, cárdigan=cardigan=rebeca, peto, bermudas, pantalón corto=pantalones cortos=shorts, "
    "pantalón cargo=cargo=pantalón de bolsillos, chaqueta vaquera, cortavientos, impermeable, chubasquero, mono=mono de trabajo, uniforme, "
    "bata de médico, bata de laboratorio, pantalón de chándal=pantalón de deporte, polo, camiseta, chaquetón, trenca, cazadora de cuero, "
    "blazer, esmoquin, chaqué, poncho, forro polar=polar, sudadera con capucha, chaleco de pesca, chaleco reflectante, "
    "chaleco salvavidas, chaleco antibalas, pantalón de esquí, mono de esquí, "
    "cartera=billetera, monedero, maleta=maletas, bolsa de deporte, riñonera, bandolera, maletín, mochila del cole, mochila de viaje, "
    "neceser, estuche, carpeta, agenda, funda del móvil=funda, funda de portátil, bolsa de playa, bolsa de la compra, "
    "koala, zarigüeya, marsupial=marsupiales, wallaby=ualabí, "
    "coche=puerta del coche=asiento del coche, avión=asiento del avión, carrito de bebé=carrito=cochecito=silla de paseo, "
    "zapatero, organizador, cinturón de herramientas=cinturón portaherramientas, carro de la compra, sofá, silla de playa, tienda de campaña, "
    "mesa de billar=billar, Doraemon, Mary Poppins=bolso de Mary Poppins",
 3: "pantalón de pinzas, chinos=pantalón chino, leggings, mallas, culotte, pantalón de ciclismo, pantalón de montaña, pantalón desmontable, "
    "sahariana, guerrera, chaquetilla, chaqueta de cocinero, casaca, kimono=quimono, batín, mono de mecánico, overol, buzo, "
    "traje de bombero, pantalón de trabajo, chaleco de cazador, chaleco táctico, chaleco multibolsillos, chaqueta de moto=chaqueta de motorista, "
    "abrigo de piel, capa, sotana, hábito, toga, babi=baby=bata del colegio, mandilón, delantal de cocina, delantal de camarero, "
    "camisa de cuadros, camisa vaquera, camisa militar, camisa hawaiana, camisa de franela, sobrecamisa=overshirt, chaleco de punto, "
    "chaleco de traje, chaqueta de punto, sudadera canguro=bolsillo canguro, falda pantalón, minifalda, vestido camisero, mono corto, "
    "pantalón de pijama, bañador=bermuda de baño, pantalón de yoga, "
    "mochila escolar, mochila de montaña, mochila de hidratación, macuto, petate, zurrón, morral, alforjas, cartuchera, canana, "
    "portadocumentos, portafolios, cartapacio, archivador, clasificador, carpeta de fundas, carpeta clasificadora, "
    "tote bag=bolsa de tela, shopper, bolso de mano, mochila de portátil, trolley, maleta de cabina, "
    "bolsa de aseo, bolsa de pañales=bolso de bebé=pañalera, cambiador, organizador de bolso, organizador de coche, organizador de armario, "
    "zapatero colgante, bolsa de herramientas, faltriquera, bolsillo del asiento, respaldo del asiento, puerta del frigorífico, "
    "mochila de bici, alforja de bici, pelícano, hámster=carrillos, ardilla, ornitorrinco, wombat, demonio de Tasmania, "
    "Kanga, Rito, Gato con Botas, cartero, carterista=ratero=ladrón, mago",
 4: "chaleco de pescador, chaleco de fotógrafo, chaqueta de caza, chaquetón marinero, pelliza, zamarra, tabardo, loden, duffle coat, "
    "barbour=chaqueta encerada, guardapolvo, bata de taller, sobretodo, gabán, levita, frac, peto vaquero, mono de pintor, "
    "bomber=chaqueta bomber, cazadora de aviador=chaqueta de aviador, chaleco acolchado, softshell, chaqueta técnica, "
    "pantalón de snow, chaqueta de snow, sujetador con bolsillo, cinturón de viaje, cinturón de dinero, "
    "marsupio, mochila portabebés=portabebés, funda nórdica, cojín, reposabrazos, butaca, silla de director, tumbona, "
    "carrito de golf, bolsa de golf, libreta, archivador de acordeón, cartera del colegio, cabás, maletín de médico, "
    "bolsa isotérmica, nevera portátil, bolsa de picnic, mochila de cámara, bolsa de fotógrafo, bolsa de manillar, "
    "bandicut, petauro del azúcar=petauro, quol, numbat, canguro arborícola, cuscús",
 5: "chilaba, guayabera, chaqueta de montar, pantalón de montar, zurrón de pastor, relojera=bolsillo del reloj, quinto bolsillo, "
    "bolsillo de parche, chaleco de árbitro, chaleco de prensa, chaleco portaplacas, mochila táctica, "
    "bolsillo mágico=bolsillo mágico de Doraemon, Pokémon=Pocket Monsters, Bolsillo de Polly=Polly Pocket",
},
"cancion_edsheeran": {
 1: "Shape of You, Perfect, Thinking Out Loud, Photograph, Bad Habits, Shivers, Castle on the Hill, Galway Girl, The A Team=A Team, "
    "Happier, I See Fire, Lego House, Sing, Eyes Closed",
 2: "Perfect Duet=Perfect con Beyoncé, Perfect Symphony=Perfect con Andrea Bocelli, Don't, Give Me Love, Afterglow, Celestial, Overpass Graffiti, "
    "Visiting Hours, 2step=2 step=Two Step, Kiss Me, Drunk, Small Bump, You Need Me I Don't Need You, Bloodstream, Tenerife Sea, Afire Love, "
    "Runaway, Nina, One, Barcelona, Dive, New Man, Supermarket Flowers, Save Myself, I Don't Care, Beautiful People, South of the Border, "
    "Blow, Antisocial, Cross Me, Take Me Back to London, Remember the Name, Put It All on Me, Best Part of Me, I Don't Want Your Money, "
    "The Joker and the Queen=Joker and the Queen, First Times, Boat, Salt Water, Life Goes On, Azizam, Sapphire, Old Phone, "
    "End Game, Everything Has Changed, River, Love Yourself, Little Things, Merry Christmas, Bam Bam, Peru, Lay It All on Me, Under the Tree",
 3: "Wake Me Up, Make It Rain, Hearts Don't Break Around Here, Nancy Mulligan, Bibia Be Ye Ye, How Would You Feel=Paean, What Do I Know, "
    "Way to Break My Heart, Nothing on You, Feels, 1000 Nights=Thousand Nights, Tides, Collide, Leave Your Life, Love in Slow Motion, "
    "Sandman, Stop the Rain, End of Youth, Colourblind=Colorblind, Spark, Curtains, Vega, Borderline, Dusty, Magical, Plastic Bag, "
    "Sycamore, The Hills of Aberfeldy=Hills of Aberfeldy, A Little More, Drive, Punchline, Head > Heels=Head Heels, "
    "Moments",
 4: "The City, Grade 8, U.N.I.=UNI, This, Gold Rush, Autumn Leaves, Sunburn, Even My Dad Does Sometimes, I'm a Mess, Shirtsleeves, "
    "Take It Back, All of the Stars, The Man, Friends, Fire Alarms, Little Bird, "
    "Fall",
 5: "The Orange Room, Wayfaring Stranger, The Parting Glass=Parting Glass, You Need to Cut Your Hair, Cold Coffee, Little Lady, "
    "Firefly, Homeless, Let It Out, Sofa",
},
"personaje_futurama": {
 1: "Fry=Philip J. Fry=Philip Fry=Philip, Leela=Turanga Leela, Bender=Bender Bending Rodríguez=Bender Rodríguez, Zoidberg=Doctor Zoidberg=John Zoidberg, "
    "Profesor Farnsworth=Farnsworth=el Profesor=Hubert Farnsworth=Hubert J. Farnsworth=Hubert, Amy=Amy Wong, Hermes=Hermes Conrad, "
    "Mordisquitos=Nibbler=Lord Nibbler, Zapp Brannigan=Zapp=Brannigan, Kif=Kif Kroker, Mamá=Mom",
 2: "Calculón=Calculon, Elzar, Scruffy=Scruffy Scruffington, Hypnosapo=Hipnosapo=Hypnotoad, la cabeza de Nixon=Nixon=Richard Nixon, "
    "Robot Diablo=el Robot Diablo, Morbo, Linda, Lrrr, Ndnd, Cubert=Cubert Farnsworth, Dwight=Dwight Conrad, LaBarbara=LaBarbara Conrad, "
    "Seymour=Seymour Asses, Flexo, URL, Smitty, Hedonismbot, Roberto, Walt, Larry, Igner, Leo Wong, Inez Wong, Yancy=Yancy Fry, Michelle, "
    "Morris=Turanga Morris, Munda=Turanga Munda, Clamps, Joey Mousepad, Donbot, Slurms McKenzie=Slurms, Petunia, Sal, Hattie McDoogal=Hattie, Wernstrom=Ogden Wernstrom, "
    "Glurmo, Robot Santa=Robot Papá Noel=Santa Claus robot, Kwanzaabot, Tinny Tim, Fishy Joe, Barbados Slim, "
    "Engendros Cerebrales=Brain Spawn=Engendro Cerebral, Mutantes=los mutantes, la cabeza de Al Gore=Al Gore, Jrrr, Coilette, Lucy Liu robot=Lucy Liu",
 3: "Abner Doubledeal, Bubblegum Tate, alcalde Poopenmeyer=Poopenmeyer, Spiro Agnew=cuerpo de Agnew, Jack Johnson, Sweet Clyde, Hombre Número 9=Number 9 Man, "
    "Hiperpollo=Hyperchicken=Hyper-Chicken, Yivo, Vyolet, Raoul, Malfunctioning Eddie, Billionairebot, Melllvar, Free Waterfall, "
    "Old Man Waterfall",
 4: "Beck, Conan O'Brien, Stephen Hawking, Gary Gygax, Nichelle Nichols, Leonard Nimoy, William Shatner",
 5: "George Takei, Walter Koenig, Jonathan Frakes, Pamela Anderson",
},
"ciudad_baleares": {
 1: "Palma=Palma de Mallorca, Ibiza=Eivissa, Mahón=Maó=Maó-Mahón, Ciudadela=Ciutadella=Ciutadella de Menorca, Manacor, Inca, Sóller, "
    "Alcudia=Alcúdia, Pollensa=Pollença, Magaluf, Sant Antoni=San Antonio=San Antonio Abad=Sant Antoni de Portmany, Santa Eulalia=Santa Eulària des Riu=Santa Eulalia del Río, "
    "Formentera, Valldemossa=Valldemosa, Deià=Deyá, Andratx=Andrach",
 2: "Calviá=Calvià, Llucmajor=Lluchmayor, Felanitx, Santanyí, Campos, Marratxí, Capdepera, Artà=Artá, Son Servera, Cala Millor, Cala Ratjada=Cala Rajada, "
    "Porto Cristo, Cala d'Or, Portocolom, Colònia de Sant Jordi=Colonia de Sant Jordi, Can Picafort, Santa Ponsa=Santa Ponça, Peguera=Paguera, "
    "Palmanova, Port d'Andratx=Puerto de Andratx, Port de Sóller=Puerto de Sóller, Port de Pollença=Puerto de Pollensa, Port d'Alcúdia=Puerto de Alcudia, "
    "El Arenal=S'Arenal=Arenal, Playa de Palma, Muro, Sa Pobla=La Puebla, Binissalem, Bunyola=Buñola, Esporles, Fornalutx, Alaró, Santa Maria del Camí, "
    "Lloseta, Sineu, Petra, Algaida, Porreres, Montuïri, Ses Salines, Cala Figuera, "
    "Es Castell=Villacarlos, Alaior=Alayor, Es Mercadal=Mercadal, Ferreries=Ferrerías, Es Migjorn Gran=Migjorn Gran, Sant Lluís=San Luis, "
    "Fornells, Cala Galdana=Cala Santa Galdana, Son Bou, Cala en Porter, Binibèquer=Binibeca=Binibeca Vell, Punta Prima, "
    "Sant Josep de sa Talaia=San José=Sant Josep, Sant Joan de Labritja=San Juan Bautista=Sant Joan, Santa Gertrudis, Sant Carles=San Carlos=Sant Carles de Peralta, "
    "Es Canar, Portinatx, Sant Rafel=San Rafael, Playa d'en Bossa=Platja d'en Bossa=Bossa, Talamanca, Cala Llonga, Cala Vadella, Cala Tarida, Jesús, "
    "Sant Francesc Xavier=San Francisco Javier=Sant Francesc, Sant Ferran de ses Roques=San Fernando=Sant Ferran, La Savina, Es Pujols, El Pilar de la Mola=La Mola, Es Caló",
 3: "Ariany, Banyalbufar=Bañalbufar, Búger, Campanet, Consell, Costitx, Escorca, Estellencs, Lloret de Vistalegre, Llubí, "
    "Mancor de la Vall, Maria de la Salut, Puigpunyent, Sant Joan de Mallorca, Sant Llorenç des Cardassar=San Lorenzo, Santa Eugènia, "
    "Santa Margalida=Santa Margarita, Selva, Sencelles, Vilafranca de Bonany=Villafranca de Bonany, Lluc, Sa Calobra, Cala Tuent, "
    "Cala Sant Vicenç=Cala San Vicente, Platja de Muro, S'Illot, Sa Coma, Cala Bona, Colònia de Sant Pere, Betlem, Cala Mesquida, Font de sa Cala, "
    "Portopetro, Cala Llombards, Es Llombards, S'Alqueria Blanca, Calonge, Cas Concos, Cala Murada, S'Horta, Son Macià, Son Carrió, "
    "Cala en Bosc, Son Xoriguer, Cala Morell, Arenal d'en Castell, Son Parc, Es Grau, Sant Climent, Llucmaçanes, Sant Tomàs=Santo Tomás, "
    "Cala Blanca, Santandria, Cap d'Artrutx, Alcaufar, S'Algar, Binisafúller, "
    "Sant Miquel de Balansat=San Miguel, Sant Llorenç de Balàfia, Sant Mateu d'Albarca, Sant Agustí des Vedrà, Santa Agnès de Corona=Santa Inés, "
    "Puig d'en Valls, Sant Vicent de sa Cala, Cala Sant Vicent, Dalt Vila, Port des Torrent, Sant Jordi de ses Salines=San Jorge, "
    "Es Cubells, Cala de Bou, Es Figueral, Cala d'Hort, Cala Comte=Cala Conta, Benirràs, Cala Salada",
 4: "Ca'n Pastilla=Can Pastilla, Es Pil·larí=Es Pillari, S'Aranjassa, Sant Jordi, Son Ferriol, Establiments, Pòrtol, Sa Cabaneta, "
    "Es Pont d'Inca, Son Sardina, Gènova=Génova, Cala Major, Illetes=Ses Illetes, Portals Nous, Bendinat, Costa d'en Blanes, El Toro, "
    "Camp de Mar, Sant Elm=San Telmo, S'Estanyol, Sa Ràpita, Cala Pi, Cala Blava, Badia Gran, Cala Agulla, Costa de los Pinos, Port de Valldemossa",
 5: "Biniaraix, Llucalcari, Orient, Galilea, Randa, Biniali, Biniamar, Caimari, Moscari",
},
"animal_polar": {
 1: "oso polar=osos polares=oso blanco, pingüino=pingüinos=pinguino, foca=focas, morsa=morsas, ballena=ballenas, zorro ártico=zorro polar=zorro blanco, "
    "reno=renos, orca=orcas, lobo ártico=lobo blanco, liebre ártica=liebre polar=liebre, búho nival=búho blanco=lechuza blanca, pingüino emperador, "
    "narval=narvales, beluga=ballena blanca, león marino=leones marinos",
 2: "caribú, buey almizclero, lemming=lemmings=leming, armiño, glotón, elefante marino, foca leopardo, foca de Weddell, foca cangrejera, "
    "foca de Groenlandia, foca arpa, foca barbuda, foca anillada, foca de Ross, foca común, lobo marino, "
    "pingüino rey=pingüino real, pingüino adelaida=pingüino de Adelia, pingüino barbijo, pingüino papúa=pingüino juanito, pingüino macaroni, pingüino saltarrocas, "
    "albatros, petrel, petrel de las nieves, págalo=skúa, charrán ártico, frailecillo, eider, arao, mérgulo, gaviota marfil, gaviota, "
    "ballena azul, ballena boreal=ballena de Groenlandia, ballena jorobada=yubarta, rorcual, cachalote, ballena minke, "
    "krill, bacalao ártico, bacalao, merluza negra, pez de hielo, tiburón de Groenlandia, salmón, "
    "lobo, oso pardo=oso grizzly=grizzly, perdiz nival=lagópodo, ánsar=ganso, cisne, husky=perro de trineo=perros de trineo, "
    "zorro rojo, ardilla de tierra ártica=ardilla ártica, mosquito, medusa, estrella de mar, erizo de mar, cangrejo real",
 3: "caribú de Peary, alce, bisonte, carnero de Dall, cabra de las Rocosas=cabra blanca, marta, nutria marina, visón, lince del Canadá=lince, "
    "musaraña, topillo, halcón gerifalte=gerifalte, halcón, halcón peregrino, cuervo, escribano nival, colimbo, "
    "ostrero, correlimos, chorlito, cormorán, pato havelda=havelda, eider real, barnacla=barnacla carinegra, ganso de las nieves=ánsar nival, "
    "fulmar, petrel gigante, paíño, priones, cormorán antártico, gaviotín antártico, paloma antártica, "
    "foca de bandas, foca encapuchada, foca moteada, lobo marino antártico, oso marino, "
    "ballena franca, ballena franca austral, rorcual común, rorcual norteño=rorcual boreal, zifio, delfín, marsopa, calderón, "
    "tiburón dormilón, raya, platija, fletán, capelán, arenque, pez dragón, draco=pez draco, nototenia, "
    "copépodos, anfípodos, pulga de mar, pulpo antártico, calamar colosal, calamar gigante, araña de mar, gusano de hielo, "
    "tardígrado=oso de agua, colémbolos, ácaros, belgica antarctica=mosquito antártico, pingüino de penacho amarillo",
 4: "zorro ártico azul, liebre de las nieves, lemming de collar, oso polar de Svalbard, reno de Svalbard, morsa del Pacífico, morsa del Atlántico, "
    "eider de anteojos, mérgulo atlántico, alca, alca común, araos, frailecillo coletudo, "
    "págalo pomarino, págalo parásito, págalo rabero, "
    "petrel antártico, petrel damero, petrel de Wilson, albatros viajero, albatros errante, albatros de ceja negra, "
    "cormorán imperial, merluza austral, austromerluza, "
    "ostrácodos, esponja antártica, estrella antártica, anémona",
 5: "foca de Ross, gaviota de Ross, gaviota de Sabine, gavión hiperbóreo, colimbo de Adams, eider de Steller, isópodo gigante",
},
"en_cine": {
 1: "palomitas=palomitas de maíz=palomitas dulces=palomitas saladas, pantalla=pantalla grande, butacas=butaca=asientos=asiento, "
    "taquilla, entradas=entrada=tickets=billetes, proyector, refrescos=refresco=bebidas=Coca-Cola, nachos, gafas 3D=gafas de 3D, salas=sala, "
    "películas=película=peli=pelis, oscuridad=a oscuras, gente=público=espectadores, cartelera=carteles=pósters=póster",
 2: "acomodador=acomodadores, linterna, pasillo=pasillos, tráiler=trailers=avances, anuncios=publicidad, salida de emergencia, luces de emergencia, "
    "altavoces=sonido=sonido envolvente=Dolby, moqueta, chuches=chucherías=golosinas, gominolas, chocolatinas, M&M's=Lacasitos, "
    "perritos calientes=perrito caliente, agua, vasos, cubos de palomitas=cubo, pajitas, servilletas, posavasos, reposabrazos, portavasos, "
    "parejas=novios, niños, cola=colas, cartel de silencio, prohibido fumar, cabina de proyección=proyeccionista, focos, telón, escenario, "
    "escaleras, rampa, baños=servicios=aseos, máquina de palomitas, mostrador=bar=ambigú, cafetería, palomitero, "
    "taquillero=taquillera, pantalla de cine, cine 3D, IMAX, VOSE=versión original=subtítulos, doblaje, créditos, "
    "fila=filas, número de asiento, butaca reclinable=butacas reclinables, butacas VIP, sala VIP, máquina de entradas=taquilla automática, "
    "carteles luminosos, póster de película, figura de cartón=photocall, aire acondicionado, frío, ruido, móviles=móvil, "
    "gente hablando, risas, sustos, pareja besándose, gente comiendo, alguien que tose, cabezas que tapan",
 3: "lámpara de proyector, bobina=bobinas=rollo de película, celuloide, proyector digital, 35 mm, sala de proyección, "
    "pantalla panorámica, pantalla curva, telón rojo, cortina, butacas de terciopelo, alfombra roja, estreno=premier, preestreno, "
    "pase de prensa, críticos, sesión matinal, sesión de noche, sesión golfa, maratón, día del espectador, carnet de cine=tarjeta de fidelización, "
    "código QR, entrada en el móvil, app del cine, promociones, combo=menú=menú de palomitas, refill, vaso grande, "
    "chucherías a granel, kikos, pipas, patatas fritas, helados, bocadillo, comida de casa escondida=comida a escondidas, "
    "mochila llena de comida, bolso con chuches, gafas polarizadas, gafas de sol, chaqueta=rebeca, manta, "
    "subwoofer, 4DX, ScreenX, butacas que se mueven=butacas D-Box, agua pulverizada, viento, olores, "
    "señal de salida, extintor, barandilla, luces del suelo=luces del pasillo, rótulo de neón, letrero, marquesina, "
    "sala 1, sala 2, cine de verano, autocine, filmoteca, multicines=multisalas, Cinesa, Yelmo, Kinépolis, Ocine, Cinépolis, "
    "seguridad=vigilante=portero, personal de limpieza=limpiadores, encargado, empleados, camarero",
 4: "anamórfico, lente anamórfica, proyector de 70 mm, cinemascope, Dolby Atmos, THX, sonido 7.1, sonido 5.1, pantalla plateada, "
    "pantalla perforada, foso de orquesta, platea, palco, anfiteatro, gallinero, entresuelo, vestíbulo=hall, guardarropa, "
    "mirilla de proyección, ventanilla, contador de aforo, cartel de NO-DO=NODO, "
    "programa de mano, programa doble, sesión continua, intermedio=descanso, butacas de madera, "
    "sala de arte y ensayo, cineclub, festival de cine",
 5: "carbones del proyector, lámpara de xenón, obturador, cruz de malta, claqueta, fotogramas=fotograma, "
    "empalmadora, rebobinadora, platos de proyección, haz de luz=luz del proyector",
},
})

MANO.update({
"forma_policia": {
 1: "policía=policías=la policía=poli=polis=la poli, madero=maderos=los maderos=madera=la madera, pasma=la pasma, "
    "picoleto=picoletos=pikoleto=los picoletos, guardia civil=guardias civiles=la Guardia Civil=civiles=los civiles, guardia=guardias, "
    "agente=agentes, municipal=municipales=los municipales=policía municipal=policía local=local=locales, "
    "nacional=nacionales=policía nacional=los nacionales, secreta=la secreta=policía secreta=secretas, bofia=la bofia, "
    "mossos=mosso=mossos d'esquadra=mossos de escuadra, ertzaina=ertzainas=ertzaintza",
 2: "urbano=urbanos=guardia urbana=la urbana, agente de la ley=agentes de la ley=agentes del orden=agente del orden, "
    "fuerzas del orden=fuerzas de seguridad=fuerzas y cuerpos de seguridad=fuerzas y cuerpos de seguridad del estado, "
    "autoridad=la autoridad=agente de la autoridad, la ley=ley, txakurra=txakurras=txakurrak=txakur, guindilla=guindillas, "
    "grises=los grises=gris, polizonte=polizontes, gendarme=gendarmes, cops=cop=police, pitufo=pitufos=los pitufos, "
    "tricornio=tricornios, benemérita=la benemérita, verdes=los verdes=los de verde, azules=los azules=los de azul, "
    "patrulla=patrullas=patrullero=patrulleros, uniformado=uniformados, inspector=inspectora, comisario=comisaria, "
    "sargento, cabo, teniente, detective=detectives, sheriff, alguacil=alguaciles, antidisturbios=los antidisturbios=UIP, "
    "GEO=GEOs=los GEO, agente de tráfico=guardia de tráfico=tráfico=los de tráfico, motorista=motoristas, "
    "policía foral=forales, policía autonómica=autonómicos=autonómica, policía judicial=la judicial, estupa=estupas, "
    "maderfaker=maderfakers, poli bueno, poli malo, agente secreto, agente encubierto=infiltrado=policía infiltrado, "
    "sabueso=sabuesos, la pestañí=pestañí=pestañi, zipaio=zipaios=cipayo=cipayos=zipaioak",
 3: "perros=los perros, cerdos=los cerdos=pigs, guripa=guripas, corchete=corchetes, esbirro=esbirros, munipa=munipas=los munipas, "
    "beltza=beltzak, sereno=serenos, carabinero=carabineros, gendarmería, bobby=bobbies, carabiniere=carabinieri, "
    "mountie=mounties, FBI, CIA, SWAT, Interpol, Europol, UCO, UDEF, Seprona, GAR, GRS, Brimo, TEDAX, CNP, NYPD, "
    "policía armada, guardia de asalto=guardias de asalto, policía militar, de paisano=policía de paisano=poli de paisano, "
    "efectivo=efectivos, dotación=dotaciones, oficial=oficiales, subinspector=subinspectora, funcionario policial, "
    "brigada, brigadilla, pareja de la Guardia Civil=pareja de la benemérita, policía portuaria, policía canaria, "
    "guardia rural, agente rural=agents rurals, agente forestal=agentes forestales, agente medioambiental, "
    "policía de barrio=policía de proximidad, vigilancia aduanera, aduanero=aduaneros, guardia fronteriza, "
    "agente de movilidad=agentes de movilidad, policía de fronteras, cuerpo nacional de policía, comisario jefe, "
    "agente federal=federales=los federales, marshal=marshals, inspector jefe, policía de la moral, policía científica=la científica",
 4: "miñón=miñones, miquelet=miquelets=migueletes, mozo de escuadra=mozos de escuadra, cuadrillero=cuadrilleros, "
    "Santa Hermandad=la Santa Hermandad, brigada político-social=la social=BPS, policía gubernativa, "
    "cuerpo de seguridad y asalto, cuerpo general de policía, flic=flics, keuf=keufs, poulet=poulets, sbirro=sbirri, "
    "Scotland Yard, Gestapo, Stasi, Carabineros de Chile, Policía Federal, Policía Nacional Civil, "
    "guàrdia urbà, inspector de policía, superintendente, "
    "agente de la policía portuaria, policía de tráfico, agente judicial",
 5: "cana=la cana, tombo=tombos, paco=pacos, yuta=la yuta, rati=ratis, tira=la tira=tiras, jura=la jura, cuico=cuicos, "
    "chota=chotas, tamarindo=tamarindos, policía caminera=caminera, ministril=ministriles, sayón=sayones, porquerón=porquerones, "
    "botón=botones, cachaco=cachacos",
},
"tiene_antena": {
 1: "coche=coches=automóvil, radio=radios, televisión=tele=televisor=teles=televisores, móvil=móviles=teléfono móvil=teléfono, "
    "hormiga=hormigas, insecto=insectos=bicho=bichos, caracol=caracoles, router=rúter=router wifi, mariposa=mariposas, "
    "cucaracha=cucarachas, satélite=satélites, walkie-talkie=walkie=walkie talkie=walkies, casa=tejado=edificio=edificios, "
    "extraterrestre=marciano=alien=extraterrestres=marcianos, abeja=abejas",
 2: "grillo=grillos, saltamontes, langosta=langostas, gamba=gambas, langostino=langostinos, cangrejo=cangrejos, bogavante, cigala=cigalas, "
    "escarabajo=escarabajos, mosca=moscas, mosquito=mosquitos, polilla=polillas, avispa=avispas, termita=termitas, chinche=chinches, "
    "mantis=mantis religiosa, libélula=libélulas, ciempiés, milpiés, cochinilla=cochinillas, babosa=babosas, mariquita=mariquitas, "
    "luciérnaga=luciérnagas, cigarra=cigarras=chicharra, abejorro=abejorros, avispón, pulga=pulgas, piojo=piojos, tijereta=tijeretas, "
    "antena parabólica=parabólica, repetidor=repetidores=torre de telecomunicaciones=torre de comunicaciones=torre de telefonía, "
    "emisora=emisora de radio, radar=radares, barco=barcos, avión=aviones, coche teledirigido=coche radiocontrol=coche de radiocontrol, "
    "dron=drones, módem, teléfono inalámbrico=inalámbrico, transistor=radio de pilas, radiocasete, radio del coche=autorradio, "
    "decodificador=TDT=receptor de TDT, GPS, robot=robots, nave espacial=nave=cohete espacial, estación espacial=ISS, "
    "sonda espacial=sonda, rover=Curiosity=Perseverance, Sputnik, tanque=carro de combate, camión=camiones, taxi, "
    "coche de policía=coche patrulla, ambulancia, autocaravana=caravana, helicóptero, submarino, radiotelescopio, rascacielos, "
    "Torre Eiffel, Teletubbies=teletubbie=Tinky Winky=Dipsy=Laa-Laa=Po, intercomunicador=vigilabebés=escuchabebés, "
    "ordenador portátil=portátil, tablet=tableta, Torrespaña=el Pirulí=Pirulí, Torre de Collserola, mi casa, el tejado de mi casa, "
    "televisión antigua=tele antigua, radio antigua, móvil antiguo=Nokia=móvil viejo, gusano de seda, oruga=orugas",
 3: "crustáceo=crustáceos, quisquilla=quisquillas, camarón=camarones, cangrejo de río, krill, pulgón=pulgones, "
    "gorgojo=gorgojos, efímera, pececillo de plata, escarabajo pelotero, escarabajo rinoceronte, ciervo volante, "
    "longicornio=escarabajo longicornio=capricornio, carcoma, mariposa nocturna, insecto palo, zapatero, tábano=tábanos, "
    "mosca de la fruta, avispa asiática=avispa velutina, hormiga reina, hormiga roja, termita reina, cucaracha americana, "
    "grillo topo=grillotopo, langosta del desierto, cochinilla de la humedad, centolla, nécora, buey de mar, galera, "
    "carabinero, santiaguiño, artemia, pulga de agua, cangrejo ermitaño, mariposa monarca, polilla esfinge, colémbolo, "
    "radio de radioaficionado=radioaficionado=emisora CB=CB=banda ciudadana, baliza=radiobaliza, radiofaro, "
    "radar meteorológico, faro, estación meteorológica, torre de control, aeropuerto, avioneta, yate, velero, pesquero=barco pesquero, "
    "buque=buques, portaaviones, fragata, camión de bomberos, autobús, furgoneta, unidad móvil=furgoneta de exteriores, "
    "teléfono satélite=teléfono por satélite, antena wifi, tarjeta wifi, punto de acceso, repetidor wifi, router 4G=router 5G, "
    "radio despertador, minicadena, equipo de música, receptor de radio, sintonizador, mando del garaje, "
    "tarjeta contactless=tarjeta sin contacto, etiqueta antirrobo=alarma antirrobo, smartwatch=reloj inteligente, "
    "consola, altavoz bluetooth, auriculares inalámbricos, ratón inalámbrico, teclado inalámbrico, "
    "Hubble=telescopio Hubble, James Webb, Voyager, estación base, torre de radio, Empire State, CN Tower, "
    "Plankton=Plancton, Abeja Maya=Maya, Willy, Flik, Hormiga Z=Z, Ant-Man, Marciano de Toy Story=marcianitos=aliens de Toy Story, "
    "babosa marina, nudibranquio, caracol de mar",
 4: "antena Yagi, dipolo, antena de cuernos, antena de látigo, antena helicoidal, radiogoniómetro, transpondedor, transceptor, "
    "radiotelescopio de Arecibo, Arecibo, Alma, Robledo de Chavela=estación de Robledo, Cebreros, Galileo, satélite Hispasat=Hispasat, "
    "Astra, Meteosat, Starlink, antena de Starlink, satélite de comunicaciones, satélite espía, AWACS, avión espía, "
    "frigánea, chinche de campo, escarabajo de la patata, pulga de mar, anfípodo, copépodo, isópodo, mariposa de la col, "
    "bombyx, polilla de la ropa, cucaracha alemana, cucaracha oriental, saltamontes verde, "
    "escarabajo tigre, escarabajo de la madera, cetonia, escarabajo sanjuanero=sanjuanero, abeja carpintera, hormiga león, "
    "hormiga cortadora de hojas, hormiga bala, avispa papelera, insecto hoja, langosta de mar, langosta espinosa, "
    "cangrejo violinista, cangrejo azul, cangrejo real, galatea",
 5: "antena de cuadro, antena Lecher, antena fractal, antena logoperiódica, antena de parche, antena rómbica, antena Marconi, "
    "rectena, radar de apertura sintética, ionosonda, sonda Juno, sonda Cassini, Rosetta, New Horizons, Pioneer, "
    "Tiangong, Mir, Skylab, Telstar, Explorer 1, Vanguard, remipedio, tisanuro, dipluro, sínfilo, paurópodo, "
    "efemeróptero, plecóptero, tricóptero, neuróptero, mecóptero, estrepsíptero, embióptero, zoráptero, grilloblátido",
},
"cancion_rihanna": {
 1: "Umbrella=ella ella=ella ella eh=Umbrella ella ella, Diamonds=shine bright like a diamond=Diamonds in the Sky, Work=work work work, Only Girl=Only Girl in the World, "
    "We Found Love=We Found Love in a Hopeless Place, Rude Boy, Love the Way You Lie, Don't Stop the Music=Dont Stop the Music, S&M=S and M, Disturbia, Stay, "
    "What's My Name=Whats My Name, Pon de Replay, SOS",
 2: "Take a Bow, Shut Up and Drive, Hate That I Love You, Unfaithful, Where Have You Been, Cheers=Cheers Drink to That, "
    "California King Bed, Man Down, Russian Roulette, Te Amo, Rehab, Needed Me, Kiss It Better, Love on the Brain, "
    "FourFiveSeconds=Four Five Seconds=4 5 Seconds, Bitch Better Have My Money=BBHMM, This Is What You Came For, Wild Thoughts, "
    "Lift Me Up, Run This Town, Live Your Life, The Monster, Pour It Up, Talk That Talk, Birthday Cake, Hard, Wait Your Turn, "
    "Breakin' Dishes=Breaking Dishes=Breakin Dishes, Good Girl Gone Bad, Loyalty, Desperado, Consideration, Rockstar 101, "
    "You Da One, Right Now, Raining Men, Princess of China, All of the Lights, Numb, Take Care, Push Up on Me, "
    "If It's Lovin' That You Want=If Its Lovin That You Want, Can't Remember to Forget You=Cant Remember to Forget You, "
    "Famous, Lemon, Too Good, Same Ol' Mistakes=Same Ol Mistakes, Higher, Close to You, Never Ending, Sex with Me, "
    "Love the Way You Lie Part II=Love the Way You Lie 2, What Now, Nobody's Business=Nobodys Business, Jump, "
    "Fly, American Oxygen, Bad Girl, Born Again, Selfish Girl, Kisses Don't Lie=Kisses Dont Lie, Photographs, "
    "Stupid in Love, Cold Case Love, Fading, Skin, Complicated, Drunk on Love, Cockiness=Cockiness Love It, Farewell, Red Lipstick",
 3: "Say It, Sell Me Candy, Lemme Get That, Question Existing, If I Never See Your Face Again, Mad House, Fire Bomb, G4L, The Last Song, "
    "We All Want Love, Roc Me Out, Watch n' Learn=Watch n Learn, Do Ya Thang, Fool in Love, Phresh Out the Runway, "
    "Loveeeeeee Song=Love Song, Get It Over With, No Love Allowed, Lost in Paradise, Mother Mary=Love Without Tragedy, "
    "James Joint, Woo, Yeah I Said It, Bad, We Ride, Break It Off, A Girl Like Me, Crazy Little Thing Called Love",
 4: "Here I Go Again, Let Me, Rush, That La La La, Willing to Wait, Music of the Sun, Now I Know, "
    "There's a Thug in My Life=Theres a Thug in My Life, You Don't Love Me=You Dont Love Me=No No No, Dem Haters, Final Goodbye, "
    "P.S. I'm Still Not Over You=PS Im Still Not Over You, Goodnight Gotham, Pose, Sledgehammer, Towards the Sun",
 5: "Dancing in the Dark, As Real As You and Me, Believe It, Hatin' on the Club=Hatin on the Club, Roll It",
},
"personaje_naruto": {
 1: "Naruto=Naruto Uzumaki, Sasuke=Sasuke Uchiha, Sakura=Sakura Haruno, Kakashi=Kakashi Hatake, Itachi=Itachi Uchiha, "
    "Gaara, Hinata=Hinata Hyuga=Hinata Hyuuga, Shikamaru=Shikamaru Nara, Rock Lee=Lee, Neji=Neji Hyuga=Neji Hyuuga, "
    "Jiraiya=Jiraiya sensei=Ero-sennin=Pervy Sage=ermitaño pervertido, Tsunade, Orochimaru, Madara=Madara Uchiha",
 2: "Minato=Minato Namikaze=Cuarto Hokage=Yondaime, Kushina=Kushina Uzumaki, Obito=Obito Uchiha, Tobi, "
    "Pain=Nagato=Pein, Konan, Kisame=Kisame Hoshigaki, Deidara, Sasori, Hidan, Kakuzu, Zetsu, Iruka=Iruka sensei, "
    "Choji=Chouji=Choji Akimichi, Ino=Ino Yamanaka, Kiba=Kiba Inuzuka, Akamaru, Shino=Shino Aburame, Tenten, "
    "Guy=Gai=Might Guy=Maito Gai=Gai sensei, Kurama=Kyubi=Kyuubi=zorro de nueve colas=Nueve Colas, "
    "Hiruzen=Hiruzen Sarutobi=Tercer Hokage=Sandaime, Hashirama=Hashirama Senju=Primer Hokage, Tobirama=Tobirama Senju=Segundo Hokage, "
    "Danzo=Danzou=Danzo Shimura, Sai, Yamato=Tenzo, Kabuto=Kabuto Yakushi, Zabuza=Zabuza Momochi, Haku, Temari, Kankuro=Kankurou, "
    "Killer Bee=Killer B=Bee, Raikage, Boruto=Boruto Uzumaki, Himawari=Himawari Uzumaki, Konohamaru=Konohamaru Sarutobi, "
    "Kaguya=Kaguya Otsutsuki, Shisui=Shisui Uchiha, Asuma=Asuma Sarutobi, Kurenai=Kurenai Yuhi, Anko=Anko Mitarashi, "
    "Suigetsu=Suigetsu Hozuki, Karin, Jugo=Juugo, Shizune, Sarada=Sarada Uchiha, Mitsuki, Kimimaro, Gamabunta, "
    "Hanabi=Hanabi Hyuga, Hiashi=Hiashi Hyuga, Fugaku=Fugaku Uchiha, Mikoto=Mikoto Uchiha, Mei Terumi=Mizukage, Onoki=Tsuchikage, "
    "Kawaki, Shikadai, Inojin, Chocho=Chouchou, Metal Lee, Ebisu, Teuchi, Ayame, Mizuki, Tazuna, Inari, "
    "Yahiko, Rin=Rin Nohara, Indra, Ashura, Hagoromo=Sabio de los Seis Caminos, Momoshiki, Isshiki, Toneri,",
 3: "Pakkun, Katsuyu, Manda, Gamakichi, Ibiki=Ibiki Morino, Shikaku=Shikaku Nara, Inoichi, Choza, Chiyo, Baki, Tayuya, Kidomaru, "
    "Jirobo, Sakon, Ukon, Dosu, Zaku, Kin, Hayate, Genma, Kotetsu, Izumo, Darui, Samui, Omoi, Karui, Kurotsuchi, Akatsuchi, "
    "Kinkaku, Ginkaku, Yagura, Han, Roshi, Fu, Utakata, Yugito, A=Cuarto Raikage, Rasa=Kazekage, Yashamaru, Matsuri, "
    "Chojuro, Ao, Mabui, Kushimaru=Kushimaru Kuriarare, Shukaku=Ichibi, Matatabi, Isobu, Son Goku=Songoku, Kokuo, Saiken, "
    "Chomei, Gyuki=Hachibi, Juubi=Diez Colas, Gamatatsu, Fukasaku, Shima, Tonton, Hamura, Tsume=Tsume Inuzuka, Hana=Hana Inuzuka, Mirai=Mirai Sarutobi, Mito=Mito Uzumaki, Sakumo=Sakumo Hatake=Colmillo Blanco, "
    "Idate, Shion, Koyuki, Sora, Yukimaru, Guren, Kinshiki, Urashiki, Code, Eida, Daemon, Amado, Boro, Kashin Koji, Jigen, "
    "Delta, Deepa, Shinki, Araya, Yodo, Sumire=Sumire Kakei, Wasabi, Namida, Iwabee, Denki, Kagura=Kagura Karatachi, "
    "Hoki, Ryogi, Tsubaki, Mugino, Ikada, Sexto Hokage, Séptimo Hokage, Quinto Hokage, Zetsu Negro, Zetsu Blanco, "
    "Deva, Asura, Preta, Naraka, Hiruko",
 4: "Mukade, Tajima=Tajima Uchiha, Butsuma=Butsuma Senju, Kagami=Kagami Uchiha, Izuna=Izuna Uchiha, Homura=Homura Mitokado, "
    "Koharu=Koharu Utatane, Torune, Fu Yamanaka, Shibi=Shibi Aburame, Gozu, Meizu, Urushi, Nonō=Nono=Nonō Yakushi, Ranmaru, Raiga=Raiga Kurosuki",
 5: "Jinin=Jinin Akebino, Jinpachi=Jinpachi Munashi, Fuguki=Fuguki Suikazan, Ameyuri=Ameyuri Ringo, Mangetsu=Mangetsu Hozuki, "
    "Kagerō=Kagero, Fūka=Fuka",
},
"ciudad_cantabria": {
 1: "Santander, Torrelavega, Castro Urdiales=Castro, Laredo, Santoña, Comillas, Santillana del Mar=Santillana, "
    "San Vicente de la Barquera=San Vicente, Potes, Reinosa, Suances, Noja, Cabárceno=Parque de Cabárceno",
 2: "Camargo, Piélagos, El Astillero=Astillero, Colindres, Cabezón de la Sal, Ramales de la Victoria=Ramales, Liérganes, Solares, "
    "Medio Cudeyo, Somo, Ribamontán al Mar, Santa Cruz de Bezana=Bezana, Mogro, Renedo=Renedo de Piélagos, Puente Viesgo, "
    "Los Corrales de Buelna=Corrales de Buelna=Los Corrales, Ampuero, Limpias, Isla, Arnuero, Bárcena Mayor, Fuente Dé, Liencres, "
    "Muriedas, Maliaño, Pedreña, Unquera, Cóbreces, Ajo, Bareyo, Güemes, Polanco, Reocín, Puente San Miguel, Sarón, Selaya, "
    "Villacarriedo, Vega de Pas, Ontaneda, Argoños, Escalante, Meruelo, Bárcena de Cicero, Guriezo, Liendo, Entrambasaguas, "
    "Santa María de Cayón, La Cavada, Alto Campoo, Matamorosa, Mataporquera, Ruente, Carmona, Valdáliga, Pesués, Hoznayo, "
    "Boo de Piélagos=Boo, Loredo, Langre, Galizano, Isla Playa, Oyambre, Mortera, Soto de la Marina, Cueto, Monte, Peñacastillo, "
    "Sardinero=El Sardinero, Cabezón de Liébana, Camaleño, Espinama, Mogrovejo, Lebeña, Liébana, Ojedo, Tresviso, Bustio",
 3: "Marina de Cudeyo, Ribamontán al Monte, Villaescusa, Castañeda, Penagos, Riotuerto, Hazas de Cesto, Voto, Soba, Ruesga, "
    "Arredondo, San Roque de Riomiera, Miera, Luena, San Pedro del Romeral, Corvera de Toranzo, Alceda, Villegar, "
    "Cartes, San Felices de Buelna, Molledo, Arenas de Iguña, Anievas, Cieza, Mazcuerras, Cabuérniga, Los Tojos, Polaciones, "
    "Tudanca, Rionansa, Puente Nansa, Lamasón, Peñarrubia, Herrerías, Bielva, Val de San Vicente, Treceño, Roiz, "
    "Ruiloba, Alfoz de Lloredo, Novales, Oreña, Ubiarco, Santa Justa, Queveda, Viveda, Barreda, Requejo, Miengo, Cuchía, "
    "Campoo de Enmedio, Hermandad de Campoo de Suso, Espinilla, Brañavieja, Valdeolea, Valdeprado del Río, Valderredible, "
    "Polientes, Las Rozas de Valdearroyo, Arija, San Miguel de Aguayo, Pesquera, Santiurde de Reinosa, Santiurde de Toranzo, "
    "Bárcena de Pie de Concha, Vega de Liébana, Cillorigo de Liébana, Pesaguero, Tama, Udías, Revilla de Camargo, "
    "Escobedo, Igollo, Sancibrián, Mompía, Sierrapando, Tanos, Ganzo, Viérnoles, Duález, Sobremazas, Heras, "
    "Elechas, Rubayo, Gajano, Orejo, Setién, Cicero, Gama, Treto, Adal, Udalla, Gibaja, "
    "Islares, Oriñón, Sámano, Cerdigo, Otañes, Mioño, Ontón, Allendelagua, Guarnizo, Boo de Guarnizo, Parbayón, "
    "Puente Arce, Zurita, Vioño, Quijano, Liaño, Arce, La Penilla, Argomilla, Totero, Esles, Pámanes, Hermosa, "
    "Solórzano, Beranga, Secadura, Bádames, Marrón, Bueras, Ojebar, Rocillo, Barcenilla",
 4: "Castillo Siete Villas, Quejo, Helgueras, Ancillo, Soano, "
    "Carriazo, Suesa, Pontejos, Agüero, "
    "Villaverde de Pontones, Navajeda, Hornedo, Valdecilla, San Vitores, Sobarzo, Obregón, Villanueva de Villaescusa, "
    "Vargas, Hijas, "
    "Iruz, Villasevil, Acereda, San Vicente de Toranzo, Esponzués, "
    "Somahoz, Las Fraguas, Lantueno, Santa Olalla, Fontibre, "
    "Nestares, Bolmir, Retortillo, Julióbriga, Fresno del Río, Aldueso, Celada de los Calderones, "
    "Villacantid, Mazandrero, Paracuelles, Proaño, Salces, Abiada, La Lomba, Soto de Campoo, "
    "Ruerrero, Cubillo de Ebro, Villanueva de la Nía, Orzales, Bustasur, Bárcena de Ebro, "
    "Cudón, Cortiguera, Hinojedo, Tagle, Ongayo, Puente Avíos, Ibio, Barcenaciones, "
    "Cos, Riocorvo, Cohicillos, Villanueva de la Peña, Riaño de Ibio, Rudagüera, Cabrojo, "
    "Ucieda, Terán, Renedo de Cabuérniga, Correpoco, Saja, "
    "Tresabuela, Uznayo, Celis, Rozadío, Cades, Cosío, Rábago, Burió, Sobrelapeña, Lafuente, "
    "Celucos, Linares, Cicera, Bores, Pendes, Lon, Turieno, Cosgaya, Brez, Tanarrio",
 5: "Prellezo, Pechón, Serdio, Molleda, Abanillas, Muñorrodero, Labarces, Luey, Cabanzón, Rioturbio, "
    "Caviedes, Lamadrid, Bustamante, Cerrazo, Golbardo",
},
"animal_rio": {
 1: "pez=peces, trucha=truchas, salmón=salmones, rana=ranas, pato=patos, nutria=nutrias, castor=castores, cocodrilo=cocodrilos, "
    "hipopótamo=hipopótamos, cangrejo de río=cangrejos de río=cangrejo, sapo=sapos, carpa=carpas, piraña=pirañas, caimán=caimanes",
 2: "anguila=anguilas, barbo=barbos, lucio=lucios, siluro=siluros, garza=garzas, martín pescador, cisne=cisnes, ánade real=azulón, "
    "cormorán=cormoranes, tortuga=tortugas=galápago=galápagos, culebra de agua=culebra viperina, renacuajo=renacuajos, tritón=tritones, "
    "salamandra=salamandras, mosquito=mosquitos, libélula=libélulas, zapatero=zapateros, sanguijuela=sanguijuelas, "
    "ornitorrinco=ornitorrincos, capibara=carpincho, anaconda=anacondas, gavial, delfín rosado=delfín de río=boto, manatí=manatíes, "
    "nutria gigante=lobo de río=ariraí, rata de agua, visón=visón europeo=visón americano, desmán ibérico=desmán, tenca=tencas, black bass=perca americana, "
    "perca=percas, esturión=esturiones=sollo, lamprea=lampreas, boga, gobio, bagre=bagres, pez gato, tilapia, oso=oso pardo=grizzly, "
    "garceta=garcetas, cigüeña negra, focha, polla de agua, gallineta, somormujo, zampullín, mirlo acuático, lavandera, "
    "ganso=gansos, oca=ocas, búfalo de agua, mejillón cebra, almeja de río, caracol de agua, "
    "rana toro, tortuga de Florida, galápago leproso, galápago europeo, cachuelo, madrilla, piscardo, bermejuela, "
    "alevín=alevines, efímera, águila pescadora, pigargo, milano negro",
 3: "salmón atlántico, trucha común, trucha arcoíris, reo=trucha marina, sábalo, alosa, saboga, anguila europea, angula=angulas, "
    "lucioperca, carpín=carpín dorado, pez rojo, gambusia, fartet, samaruc, colmilleja, lamprehuela, blenio de río, espinoso, "
    "cacho, calandino, jarabugo, pardilla, loína, barbo comizo, barbo gitano, barbo de Graells, barbo colirrojo, "
    "rutilo, alburno, pez sol, perca sol, siluro europeo, esturión del Guadalquivir, "
    "cangrejo señal, cangrejo rojo=cangrejo americano=cangrejo de Luisiana, cangrejo autóctono, náyade=náyades, margaritifera, caracol manzana, "
    "camarón de río, pulga de agua, hidra, planaria, tricóptero, garapito, notonecta, escorpión de agua, "
    "escribano de agua, girino, ditisco, nepa, gerris, plecóptero, efemeróptero, odonato, caballito del diablo, "
    "mosquito tigre, simúlido=mosca negra, quironómido, tábano, mosca de las piedras, "
    "avetoro, avetorillo, martinete, garza imperial, garza real, garcilla, rascón, calamón, chorlitejo, andarríos, "
    "carricero, ruiseñor bastardo, buscarla, pájaro moscón, bigotudo, porrón, cerceta, cuchara, "
    "pato mandarín, pato colorado, ánsar, ánade friso, ánade rabudo, malvasía, garza azul, jabirú, ibis, espátula, "
    "rana común, rana patilarga, rana de San Antonio=ranita de San Antonio, sapo partero, sapo corredor, sapillo pintojo, "
    "gallipato, tritón jaspeado, tritón palmeado, tritón alpino, salamandra rabilarga, culebra de collar, "
    "musaraña de agua=musgaño, rata almizclera, coipú=rata nutria, ratón de agua, "
    "nutria europea, nutria de río, castor europeo, castor americano",
 4: "piraña roja, pez tigre, pirarucú=arapaima, pez arawana=arowana, payara, dorado, tambaquí, pacú, raya de río=raya de agua dulce, "
    "anguila eléctrica, pez pulmonado, pez cebra, guppy=guppi, tetra neón, escalar, disco, oscar, cíclido, platy, molly, "
    "cocodrilo del Nilo, cocodrilo de agua salada, caimán de anteojos, yacaré, caimán negro, aligátor=caimán americano, "
    "gavial falso, tortuga mordedora, tortuga caimán, tortuga matamata, tortuga de caparazón blando, "
    "anaconda verde, serpiente de agua, cobra de agua, iguana verde, basilisco, varano del Nilo, "
    "hipopótamo pigmeo, tapir, delfín del Ganges, delfín del Indo, baiji=delfín del Yangtsé, "
    "ajolote=axolotl, salamandra gigante, hellbender, olm=proteo, sirena, anfiuma, necturo, "
    "martín pescador gigante, garza goliat, picozapato, cigüeña de pico abierto, anhinga=pato aguja, pelícano, "
    "mirlo acuático americano, jacana, gallareta, "
    "mapache, "
    "langostino de río, gamba de agua dulce, camarón gigante de río, almeja asiática, mejillón de río, sanguijuela medicinal",
 5: "pez arquero, pez hacha, pez cuchillo, esturión beluga, esturión blanco, "
    "salmón del Danubio=huchen, tímalo, coregono, salvelino, perca del Nilo, pez gato del Mekong, "
    "pez gato gigante, piraíba, candirú, pez vampiro, raya motoro, pez sierra de agua dulce, tiburón toro, "
    "desmán ruso, solenodonte, potamogale, "
    "gavial del Ganges, falso gavial malayo, cocodrilo del Orinoco, cocodrilo siamés, caimán del Paraguay, "
    "salamandra gigante china, salamandra gigante japonesa, tritón del Montseny, tritón pirenaico, rana de Darwin, rana de cristal",
},
"en_biblioteca": {
 1: "libros=libro, estanterías=estantería=baldas=estantes, mesas=mesa, sillas=silla, ordenadores=ordenador=ordenadores públicos, "
    "bibliotecario=bibliotecaria=bibliotecarios, silencio, carnet de biblioteca=carné de biblioteca=carnet=tarjeta de la biblioteca, "
    "estudiantes=estudiante, revistas=revista, periódicos=periódico=prensa, diccionarios=diccionario, enciclopedias=enciclopedia, "
    "mostrador=mostrador de préstamo, préstamo=préstamos, lámparas=lámpara=flexo=flexos, wifi",
 2: "cómics=cómic=tebeos, mangas=manga, novelas=novela, cuentos=cuento, sección infantil=zona infantil, sala de estudio=sala de lectura, "
    "fotocopiadora=fotocopias, impresora=impresión, escáner, catálogo=catálogo informático=buscador, fichas=fichero=ficheros, "
    "atlas, mapas=mapa, globo terráqueo=bola del mundo, películas=DVD=DVDs, CDs=CD=música, audiolibros, libros electrónicos=ebook=ebooks, "
    "tablets, enchufes=enchufe, taquillas, sofás=sofá=sillones=butacas, alfombra, puf=pufs, cojines, carteles=cartel de silencio, "
    "tablón de anuncios=corcho, horario, reloj, cámaras, arco de seguridad=detector antirrobo=alarma, códigos de barras=código de barras, "
    "pegatinas=tejuelos=tejuelo, sellos=sello, devolución=buzón de devoluciones, multas=multa=sanción, plazos, "
    "libros de texto, apuntes, opositores=gente estudiando=gente opositando, niños, abuelos=jubilados, cuentacuentos, club de lectura, "
    "talleres, exposición=exposiciones, presentaciones de libros, autores, escaleras=escalera, ascensor, baños=servicios=aseos, "
    "máquina de café=máquina expendedora, fuente de agua, papelera, perchero, carro de libros=carrito, escalera de mano, "
    "biblias=biblia, poesía, teatro, ensayo, historia, ciencia, arte, biografías, libros de cocina, guías de viaje, "
    "libros antiguos, manuscritos, novedades, más vendidos, best sellers=bestsellers, polvo, olor a libro, "
    "subrayadores=fluorescentes, bolígrafos, papel, folios, estuche, mochilas, portátiles, cascos=auriculares, "
    "gafas, ventanas, calefacción, aire acondicionado, gente durmiendo, alguien que tose, ruido de páginas",
 3: "fondo=fondo bibliográfico, depósito, archivo, hemeroteca, mediateca, videoteca, fonoteca, cartoteca, sección de referencia, "
    "obras de consulta, sala de consulta, sala de investigadores, cabinas de estudio=cubículos, "
    "signatura=signaturas, CDU=Clasificación Decimal Universal, Dewey=sistema Dewey, ISBN, ISSN, registro, inventario, "
    "lector de códigos=lector de código de barras, pistola de códigos, etiquetas RFID=RFID, máquina de autopréstamo=autopréstamo, "
    "reserva=reservas, renovación=renovar, préstamo interbibliotecario, desiderata, "
    "OPAC, base de datos=bases de datos, repositorio, tesis=tesis doctorales, trabajos de fin de grado=TFG, TFM, "
    "memorias, actas, publicaciones periódicas, boletines oficiales=BOE, anuarios, colecciones, colección local, "
    "sección local, sección de idiomas, lectura fácil, letra grande, braille=libros en braille, audiolibros en CD, "
    "lupas=lupa, atriles=atril, portalibros, sujetalibros=apoyalibros, marcapáginas=puntos de libro, forro=forros=forro plástico, "
    "cinta adhesiva, pegamento, grapadora, tijeras, cúter, sellos de la biblioteca, tampón, almohadilla, ex libris, "
    "carros, escalerillas, estanterías móviles=compactus=armarios compactos, vitrinas, expositores, novedades del mes, "
    "guía de lectura, bibliografías, lotes de libros, maleta viajera, bebeteca, ludoteca, zona joven, zona de silencio, "
    "zona de trabajo en grupo, salas de grupo, aula de formación, salón de actos, auditorio, conserje=conserjería, vigilante, "
    "ratones de biblioteca=ratón de biblioteca, polillas, pececillo de plata, ácaros",
 4: "incunables=incunable, códices=códice, pergaminos=pergamino, papiros, palimpsesto, facsímiles=facsímil, microfilm=microfichas=lector de microfichas, "
    "fondo antiguo, sala de reserva, cámara acorazada, depósito climatizado, restauración=taller de restauración, encuadernación=encuadernador, "
    "cadenas=libros encadenados, mapamundi, "
    "biblioteca circulante, bibliobús, biblioplaya, biblioteca de aula, bibliopiscina, punto de lectura, "
    "ficha catalográfica, catálogo de autores, catálogo de materias, catálogo topográfico, kárdex, "
    ", "
    "bibliófilo, bibliómano, documentalista, archivero, auxiliar de biblioteca, técnico de biblioteca, becario",
 5: "atril de coro, cantoral, salterio, libro de horas, beato, beato de Liébana, códice Calixtino, glosas emilianenses, "
    "lectoras de microfilm, termohigrómetro, deshumidificador, cámara de fumigación, archivadores de planos, planera, "
    "caja de conservación, papel japonés, cola de almidón, prensa de encuadernar, telar de costura, plegadera, "
    "ex libris grabado, sello en seco",
},
})

# 12 de diciembre de 2026 (automático)
MANO.update({
"forma_hablar": {
 1: "charlar=charla, conversar=conversación=conversa, decir, platicar, parlotear, cotorrear, rajar, largar=largar por esa boquita, cascar, chismorrear=cotillear=cotilleo, "
    "comunicar=comunicarse, dialogar=diálogo, contar, expresar=expresarse, darle a la lengua=darle a la sinhueso, pegar la hebra=darle a la hebra",
 2: "chacharear=cháchara, parlar=parla, palique=estar de palique=dar palique, largo y tendido=hablar largo y tendido, "
    "enrollarse=soltar el rollo, dar la charla=pegar la charla=echar la charla, dar la chapa=chapa, dar la brasa=brasa, dar la tabarra=tabarra, "
    "hablar como una cotorra=cotorra, hablar por los codos=por los codos=rajar por los codos, "
    "murmurar, susurrar, cuchichear=cuchicheo, balbucear=balbucir, tartamudear, gritar, chillar, vocear, "
    "farfullar, mascullar, musitar, decir en voz baja, opinar, comentar, mencionar, explicar, narrar, relatar, "
    "argumentar, debatir=debate, discutir, departir, tertuliar=tertulia, exponer, declarar, manifestar, pronunciar, "
    "intervenir, tomar la palabra, dirigirse a alguien, arengar=arenga, sermonear=sermón, disertar, perorar=perorata, "
    "cantar=cantarlo todo, chivarse, irse de la lengua, soltar la lengua, desembuchar, confesar, "
    "ponerse al día, intercambiar impresiones, verbalizar, articular, vocalizar, recitar, predicar, "
    "llamar=llamar por teléfono=telefonear, chatear, wasapear",
 3: "garlar, charlotear, chamullar, parlamentar, conferenciar, coloquio, picotear, "
    "poner verde=poner a parir, criticar, despotricar, "
    "darle a la húmeda, darle a la mui=mui, darle al pico=pico=tener mucho pico, darle a la mojarra=mojarra, irse de la mui, "
    "echar una parrafada=parrafada, echar un parrafito=parrafito, "
    "hacer corrillo=corrillo, estar de cháchara, charleta=estar de charleta, charlita, "
    "enrollarse como las persianas=enrollarse como una persiana, soltar una retahíla=retahíla, soltar un mitin=dar un mitin=mitin, "
    "dar la vara=vara, dar la lata=lata, comer la oreja=comer la cabeza, calentar la cabeza, "
    "cantar las cuarenta, decir cuatro cosas, poner los puntos sobre las íes, "
    "charlatán=ser un charlatán, loro=ser un loro, parlanchín=ser un parlanchín, "
    "chapurrear, comerse las palabras, hablar entre dientes, refunfuñar, rezongar, gruñir, "
    "bisbisear=bisbiseo, secretear=secreteo, rumorear=rumor, divulgar, "
    "pontificar, sentar cátedra, filosofar, discursear, mensajear, videollamada",
 4: "pico de oro=ser un pico de oro, labia=tener labia, verborrea=tener verborrea, "
    "logorrea, verbosidad, locuacidad=locuaz, facundia, elocuencia, oratoria, "
    "hablar más que un sacamuelas=sacamuelas, hablar más que siete=más que siete, "
    "hablar más que un loro, hablar como un papagayo=papagayo, "
    "hablar por hablar, hablar a tontas y a locas, hablar en plata, hablar claro, hablar en cristiano, "
    "no tener pelos en la lengua, diálogo de besugos=conversación de besugos, "
    "glosar, comentar la jugada, poner al corriente, dar parte, informar, anunciar, proclamar, pregonar=pregón, "
    "interpelar, replicar, objetar, alegar, aseverar, afirmar, "
    "parafrasear, enunciar, proferir, espetar, soltar una fresca",
 5: "chismear, comadrear, chinchorrear, charlatanear, badajear, "
    "soliloquio=soliloquiar, monólogo=monologar, homilía, plática, alocución, prédica, parlamento, filípica, catilinaria, "
    "algarabía, guirigay, galimatías, jerigonza, cantinflear",
},
"tiene_cuello": {
 1: "persona=personas=humano=ser humano, jirafa, botella, camisa, jersey, camiseta, cisne, guitarra, abrigo, vestido, polo=polo de Lacoste, "
    "chaqueta, sudadera, garrafa",
 2: "cuerpo, niño, bebé, caballo, avestruz, flamenco, pato, ganso=oca, gallina, gallo, pavo, llama, alpaca, camello, dromedario, "
    "perro, gato, vaca, burro, oveja, cabra, ciervo, león, tigre, oso, mono, gorila, elefante, cebra, "
    "dinosaurio, diplodocus, braquiosaurio, tortuga, garza, cigüeña, buitre, águila, paloma, loro, "
    "violín, violonchelo=chelo, contrabajo, bajo, ukelele, laúd, bandurria, mandolina, banjo, guitarra eléctrica, guitarra española, "
    "botella de vino, botella de agua, botellín=botella de cerveza, jarrón, florero, frasco, botijo, cántaro, ánfora, vasija, "
    "matraz, damajuana, decantador, licorera, biberón, "
    "blusa, chaleco, rebeca, cárdigan, gabardina, plumífero=plumas, cazadora, bata, uniforme, jersey de cuello alto=cuello alto, "
    "cuello vuelto=cuello de cisne, cuello redondo, cuello de pico, cuello mao, "
    "muñeco, muñeca, peluche, estatua, escultura, maniquí, busto",
 3: "útero=cuello del útero=cuello uterino=cérvix, fémur=cuello del fémur, diente=cuello del diente=muela, "
    "vejiga=cuello de la vejiga, pie=cuello del pie, húmero=cuello del húmero, matriz, "
    "botella de leche, botella de champán=botella de cava, botella de anís, botella de Coca-Cola, "
    "bombona, termo, cantimplora, alambique, retorta, redoma, ampolla, vial, "
    "jarra, aguamanil, aceitera, vinagrera, porrón, garrafón, botellón, botella de plástico, "
    "globo, mono de trabajo, bata de médico, sotana, toga, esmoquin, frac, chaqué, kimono, "
    "grulla, ibis, espátula, cormorán, somormujo, pelícano, marabú, "
    "emú, ñandú, casuario, guanaco, vicuña, gacela, impala, antílope, alce, reno, "
    "plesiosaurio, saurópodo, apatosaurio, brontosaurio, iguana, lagarto, cocodrilo, "
    "sitar, viola, viola de gamba, balalaica, charango, bouzouki, tiorba, "
    "zanfona, rabel, laúd árabe=oud, vihuela, requinto, bajo eléctrico, "
    "grifo de cuello de cisne=grifo, flexo=lámpara flexo=lámpara, micrófono de cuello de cisne",
 4: "cuello del radio, escápula=cuello de la escápula, astrágalo=cuello del astrágalo, mandíbula=cuello de la mandíbula, "
    "páncreas=cuello del páncreas, vesícula biliar=cuello de la vesícula, costilla, saco herniario, "
    "sifón, cartucho=vaina=casquillo, "
    "cuello de pajarita, cuello duro, gorguera, gola, golilla, alzacuellos=cura, "
    "cuello Peter Pan, cuello bebé, cuello barco, cuello halter, cuello smoking, cuello chimenea, cuello perkins, "
    "camisa de cuello italiano, camisa button down, "
    "frasco de perfume=perfume, bote de champú, ánfora griega, lécito, enócoe, hidria, "
    "cántara, alcarraza, jarro, "
    "lira, guitarra barroca, guitarra clásica, guitarra flamenca, timple, tres cubano, cuatro venezolano, cavaquinho, viola d'amore",
 5: "matraz Erlenmeyer=Erlenmeyer, matraz aforado, matraz de fondo redondo, balón de destilación, kitasato, "
    "matraz de cuello de cisne=matraz de Pasteur, "
    "botijo de Agost, botijo de Andújar, "
    "vihuela de arco, laúd renacentista, archilaúd, bandola, bandolón, octavilla, cistro, guitarra portuguesa",
},
"cancion_dualipa": {
 1: "New Rules, Levitating, Don't Start Now=Dont Start Now, Physical, One Kiss, Houdini, Dance the Night, Cold Heart, "
    "Training Season, Break My Heart, IDGAF, Illusion",
 2: "Be the One, Hotter than Hell, Blow Your Mind=Blow Your Mind (Mwah)=Mwah, Electricity, Kiss and Make Up, Scared to Be Lonely, "
    "Fever, Love Again, Hallucinate, We're Good=Were Good, Future Nostalgia, Pretty Please, Good in Bed, Boys Will Be Boys, Cool, "
    "Sweetest Pie, Prisoner, Un Día=Un Dia=Un Día (One Day)=One Day, Last Dance, Genesis, Lost in Your Light, "
    "Thinking 'Bout You=Thinking Bout You, No Goodbyes, Garden, Begging, Homesick, Dreams, Room for 2=Room for Two, Bad Together, New Love, Running, Want To",
 3: "These Walls, End of an Era, Whatcha Doing, French Exit, Falling Forever, Anything for Love, Maria, Happy for You, "
    "Swan Song, Demeanor, No Lie, If It Ain't Me=If It Aint Me, "
    "Levitating remix=Levitating feat DaBaby",
 4: "Can They Hear Us, High, Not My Problem, Love Is Religion, That Kind of Woman",
 5: "",
},
"personaje_reyleon": {
 1: "Simba, Mufasa, Scar, Nala, Timón=Timon=el suricato, Pumba=Pumbaa=el jabalí, Rafiki=el mandril=el mono, Zazu=el pájaro",
 2: "Sarabi=la madre de Simba, Shenzi, Banzai, Ed, las hienas=hienas, Kiara, Kovu, Zira, Nuka, Vitani, Simba de pequeño=Simba cachorro",
 3: "Kion, Sarafina, Ono, Bunga, Fuli, Beshte, Taka, Kiros, Kopa, Ma=la madre de Timón, tío Max, Janja, Makini, "
    "Rani, Ushari, Mzingo, Eshe, Obasi, Afia, Chumvi, Tama, Tojo",
 4: "Ahadi, Uru, Kula, Mbali, Tiifu, Zuri, Cheezi, Chungu, Jasiri, Reirei, Goigoi, Kiburi, Kenge, Makucha, "
    "Anga, Baliyo, Nirmala, Askari, Shujaa, Mtoto, Kinyonga",
 5: "Mbeya, Hadithi, Ma Tembo, ",
},
"ciudad_navarra": {
 1: "Pamplona=Iruña=Iruñea, Tudela, Estella=Lizarra=Estella-Lizarra, Tafalla, Olite=Erriberri, Sangüesa=Zangoza, Elizondo, "
    "Roncesvalles=Orreaga, Javier, Puente la Reina=Gares, Burlada=Burlata, Barañáin, Corella, Viana",
 2: "Villava=Atarrabia, Zizur Mayor=Zizur Nagusia=Zizur, Ansoáin=Antsoain, Berriozar, Huarte=Uharte, Egüés=Valle de Egüés=Sarriguren, "
    "Noáin=Noain, Cintruénigo, Peralta=Azkoien, San Adrián, Lodosa, Alsasua=Altsasu, Bera=Vera de Bidasoa, Lesaka, Leitza, "
    "Baztán=valle de Baztán, Zugarramurdi, Urdax=Urdazubi, Ochagavía=Otsagabia, Isaba=Izaba, Roncal=Erronkari=valle del Roncal, "
    "Burguete=Auritz, Lumbier=Irunberri, Aoiz=Agoitz, Cascante, Fitero, Castejón, Marcilla, Caparroso, Milagro, Valtierra, "
    "Arguedas, Ribaforada, Buñuel, Cortes, Villafranca, Mendavia, Lerín, Andosilla, Azagra, Los Arcos, Artajona, Ujué=Uxue, "
    "Mendigorría, Larraga, Falces, Funes, Irurtzun, Etxarri Aranatz=Echarri Aranaz, Lekunberri, Santesteban=Doneztebe, Zubiri, "
    "Beriáin, Cizur, Ayegui=Aiegi, Villatuerta, Murchante, Ablitas, Fustiñana",
 3: "Amaiur=Maya, Arizkun, Erratzu, Etxalar, Igantzi, Arantza, Sunbilla, Goizueta, Elgorriaga, Ituren, Zubieta, Doneztebe, "
    "Lakuntza, Arbizu, Uharte Arakil, Bakaiku, Iturmendi, Urdiain, Olazagutía=Olazti, Ziordia, "
    "Burgui=Burgi, Vidángoz=Bidankoze, Garde, Uztárroz=Uztarroze, Urzainqui, Esparza de Salazar, Jaurrieta, Ezcároz=Ezkaroze, "
    "Abaurrea Alta, Abaurrea Baja, Orbaitzeta, Aribe, Garralda, Espinal=Aurizberri, Erro, Mezkiritz, Larrasoaña, Esteribar, "
    "Aibar=Oibar, Cáseda, Gallipienzo, Sada, Yesa, Liédena, Leyre, Lizoain, Urroz, Monreal, Unciti, "
    "Tiebas, Pueyo, Barásoain, Garínoain, Olóriz, Miranda de Arga, Berbinzana, Mélida, Carcastillo, Santacara, Murillo el Fruto, "
    "Pitillas, Beire, San Martín de Unx, Mañeru, Cirauqui, Obanos, Uterga, Muruzábal, Legarda, Etxauri, "
    "Sesma, Cárcar, Torres del Río, Allo, Dicastillo, Arróniz, Abárzuza, Lezáun, Améscoa, Zudaire, Arellano, Oteiza, "
    "Monteagudo, Tulebras, Barillas, Cadreita, Cabanillas, Mendavia, "
    "Orkoien, Ororbia, Mutilva=Mutilva Baja, Aranguren, Galar, Cordovilla, Badostáin, Olaz, Gorraiz, Olloki, Burlada, ",
 4: "Valcarlos=Luzaide, Eugi, Urtasun, Zilbeti, Linzoáin, Saigots, Biskarret=Viscarret, Gerendiain, "
    "Lantz, Olague, Anué, Ultzama=valle de Ultzama, Larraintzar, Lizaso, Iraizotz, Auza, Arraitz, Gartzain, Almandoz, Berroeta, "
    "Oieregi, Narbarte, Legasa, Oronoz, Mugaire, Irurita, Lekaroz, Elbete, Azpilkueta, Gorostapolo, Aniz, Ziga, Errazu, "
    "Areso, Betelu, Araitz, Larraun, Basaburua, Imotz, Atez, Odieta, Juslapeña, Iza, Ollo, Goñi, Guesálaz, Salinas de Oro, "
    "Yerri=Deierri, Guirguillano, Echarri, Belascoáin, Zabalza, Bidaurreta, Arraiza, "
    "Murillo el Cuende, Rada, Traibuenas, Mélida, Figarol, Sansoain, Leoz, Orísoain, "
    "Valle de Yerri, Allín, Metauten, Ancín, Mendilaz, Murieta, Zúñiga, Mendaza, Mirafuentes, Nazar, Aguilar de Codés, "
    "Torralba del Río, Espronceda, Desojo, Lazagurría, Bargota, Armañanzas, Sansol, El Busto, Genevilla, Cabredo, Lapoblación, Meano, Marañón",
 5: "Uztarroze, Gallués, Navascués, Castillonuevo, Romanzado, Urraúl Alto, Urraúl Bajo, "
    "Arce=Artzi, Oroz-Betelu, Lónguida, Izagaondoa, Ibargoiti, Elorz, Unzué, Ezprogui, Lerga, Eslava, Petilla de Aragón, "
    "Undiano, Ciriza, Cendea de Olza, Cendea de Cizur, Cizur Menor=Zizur Txikia, Sartaguda, "
    "Ezcabarte, Oláibar, Lizoáin-Arriasgoiti, Valle de Arce, "
    "Basaburua Mayor, Ergoiena, Burunda, Arakil, Irañeta, Huarte-Araquil, Etxarren, Ihabar, Errotz, Hiriberri, Villanueva de Arakil",
},
"animal_nocturno": {
 1: "búho, murciélago, lechuza, gato, mochuelo, zorro, mapache, erizo, polilla, luciérnaga, ratón, rata, hámster",
 2: "cárabo, autillo, búho real, tejón, jabalí, lobo, hiena, leopardo, león, jaguar, puma, pantera, lince, "
    "zarigüeya, puercoespín, armadillo, koala, kiwi, oso hormiguero, lirón, gineta, garduña, comadreja, nutria, "
    "grillo, cucaracha, escorpión=alacrán, araña, mosquito, gecko=salamanquesa, sapo, rana, serpiente, víbora, cocodrilo, "
    "chotacabras, tarsero, loris, lémur, aye-aye, galago, kinkajú, ocelote, chinchilla, ",
 3: "zorro del desierto=fénec, gato montés, marta, turón, visón, hurón, musaraña, jerbo, "
    "murciélago vampiro=vampiro, zorro volador, murciélago de herradura, murciélago orejudo, "
    "lechuza común, búho chico, búho campestre, mochuelo boreal, cárabo lapón, "
    "martinete, alcaraván, "
    "civeta, wombat, demonio de Tasmania, ornitorrinco, equidna, pottos=potto, mono nocturno=mirikiná, "
    "tapir, hipopótamo, cerdo hormiguero, pangolín, serval, caracal, gato de Pallas=manul, "
    "tarántula, ciempiés, cochinilla, babosa, caracol, lombriz, tijereta, mariposa nocturna=esfinge, "
    "salamandra, tritón, culebra, boa, pitón, anguila, morena, pez linterna, pulpo, "
    "zorro rojo, coyote, chacal, oso, oso pardo, mofeta, tejón de la miel, glotón",
 4: "lirón careto, lirón gris, ratón de campo, ratón espiguero, rata parda, rata negra, topillo, musgaño, "
    "nóctulo, murciélago ratonero, murciélago de cueva, murciélago enano, murciélago hortelano, murciélago de Cabrera, "
    "chotacabras gris, chotacabras pardo, búho nival, lechuza campestre, mochuelo de madriguera, búho pescador, "
    "guácharo, kakapo, kiwi marrón, potoo=nictibio, podargo, nictibio, "
    "rata canguro, ratón saltador, jerbo de cola larga, gálago, loris perezoso, tarsero filipino, aye aye, "
    "binturong, fosa, kinkajú, olingo, cacomixtle, "
    "erizo pigmeo, erizo africano, erizo moruno, petauro del azúcar=petauro, falangero, cuscús, quoll, bandicut, bilby, "
    "escolopendra, solífugo, opilión, polilla esfinge, mariposa luna, polilla atlas, ciervo volante, "
    "luciérnaga europea, gusano de luz, sapo partero, sapo corredor, rana de San Antonio, gallipato, "
    "salamanquesa rosada, víbora hocicuda, culebra de escalera, culebra lisa",
 5: "autillo europeo, cárabo común, búho moteado, lechuza de campanario, mochuelo chico, "
    "nóctulo grande, nóctulo pequeño, murciélago rabudo, murciélago de bosque, murciélago de oreja de ratón, "
    "zorro volador de Livingstone, lémur ratón, ayeaye, "
    "chotacabras cuellirrojo, martinete común, alcaraván común, "
    "rata almizclera, desmán ibérico=desmán, musaraña gris, musaraña enana, musgaño de Cabrera, "
    "polilla de la cera, mariposa calavera=esfinge de la calavera, pavón nocturno, ",
},
"en_estacion_tren": {
 1: "tren=trenes, andén=andenes, vías=vía, taquilla=taquillas, billetes=billete, revisor, maletas=maleta=equipaje, pantallas=paneles=panel de horarios, "
    "reloj, viajeros=pasajeros=gente, cafetería, bancos=banco, máquina de billetes=máquinas expendedoras de billetes, megafonía=altavoces",
 2: "horarios=horario, salidas, llegadas, vestíbulo=hall, consigna, tornos=torno, control de seguridad=escáner=arco de seguridad, "
    "cinta de equipaje, policía, vigilante=seguridad, maquinista, jefe de estación, personal de Renfe=Renfe, Adif, AVE, Cercanías, "
    "Rodalies, Alvia, Avant, Media Distancia, Ouigo, Iryo, locomotora, vagones=vagón, "
    "baños=aseos=servicios, sala de espera, kiosco=quiosco, prensa=periódicos, tienda, Relay, máquina de café=máquina expendedora, "
    "escaleras mecánicas=escalera mecánica, ascensor, escaleras, carritos=carrito portaequipajes, paso subterráneo, pasarela, "
    "parking=aparcamiento, taxis=parada de taxis, autobuses=parada de autobús, metro, alquiler de coches, "
    "punto de información=información, atención al cliente, oficina de objetos perdidos=objetos perdidos, "
    "línea amarilla, señales, semáforos=semáforo ferroviario=semáforo, catenaria, raíles=rieles, traviesas, agujas=cambio de agujas, "
    "silbato, palomas, gente con prisa=prisas, besos, mochilas, bicicletas, despedidas, reencuentros, retrasos=retraso, "
    "restaurante, bar, Burger King, McDonald's, Starbucks, Rodilla, Pans, farmacia, cajero=cajeros, "
    "enchufes=puntos de carga, wifi, papeleras, fuente, cámaras de vigilancia=cámaras, carteles, mapa=plano",
 3: "marquesina, cubierta, bóveda, jardín tropical=jardín de Atocha, tortugas de Atocha=tortugas, sala VIP=sala Club, "
    "validadora=canceladora, tarjeta de transporte, abono, bonos, pantalla de vías, número de vía, "
    "tren de cercanías, tren regional, tren nocturno=tren hotel, Talgo, Euromed, Intercity, tren de mercancías=mercancías, "
    "contenedores, grúa, muelle de carga, playa de vías, cocheras, talleres, depósito de locomotoras, "
    "placa giratoria, topera=parachoques, señalización, enclavamiento, puesto de mando, CTC, cabina de señalización, "
    "farolas, banderín, gorra de jefe de estación, paleta del jefe de estación=paleta, campana, "
    "interventor, auxiliar de estación, mozo de equipajes=mozo, limpiadores, azafatas=azafata, personal de atención a viajeros, "
    "asistencia PMR=Atendo, rampas, salvaescaleras, plataforma elevadora, pavimento podotáctil, "
    "taquillas de consigna, lockers, fotomatón, librería, floristería, panadería, Tagliatella, Pomodoro, "
    "música ambiente, piano=piano público, grafitis, músicos callejeros=músicos, mendigos, carteristas, "
    "turistas, mochileros, soldados, estudiantes, cola, gente durmiendo, perros guía, "
    "andén central, andén lateral, vía muerta, apeadero, pasos a nivel=paso a nivel, barreras, "
    "megáfono, aviso de salida, pitido, humo, vapor, tren de vapor, pantógrafo",
 4: "tren botijo, tren de la fresa, tren turístico, Transcantábrico, Al Andalus, Costa Verde Express, Expreso de La Robla, "
    "FEVE, Euskotren, FGC=Ferrocarrils de la Generalitat, FGV, Serveis Ferroviaris de Mallorca, "
    "ancho ibérico, ancho internacional, cambiador de ancho, tercer carril, balasto, "
    "baliza=balizas, ASFA, ERTMS, LZB, contrapeso, poste kilométrico, marcador de vía, "
    "cantina, fonda, estafeta de correos, telégrafo, lampistería, muelle de mercancías, báscula, "
    "aguada, depósito de agua, grúa hidráulica, carbonera, puente giratorio, rotonda, "
    "reloj de estación, reloj de andén, pizarra de horarios, panel de paletas, "
    "jefe de circulación, guardagujas, guardabarreras, factor, capataz, sobrestante, "
    "furgón, coche cama, coche restaurante, coche cafetería, litera, compartimento, "
    "estación término, estación pasante, estación fantasma, ",
 5: "garita, casilla, cocherón, apartadero, desvío, corazón de cruzamiento, contracarril, "
    "ripador, dresina, zorrilla, vagoneta, batea, tolva, plataforma, "
    "mozo de cuerda, carretilla de equipajes, ",
},
})

MANO.update({
"forma_vomitar": {
 1: "potar=pota, echar la pota=potada=echar una potada, devolver, echar la papilla=echar hasta la primera papilla=echar la primera papilla, "
    "arrojar, echar la comida=echar lo que has comido, regurgitar, vomitona=echar una vomitona, echar las tripas=echar hasta las tripas, "
    "echar la pizza, gomitar=gomitona=gómito, cambiar la peseta, echar la pota en el váter",
 2: "echar el desayuno, echar la cena, echar la comida de ayer, echar el bocadillo, echar las entrañas, echar el hígado=echar los hígados=echar hasta los hígados, "
    "echar hasta el alma=echar el alma, echar la bilis=echar bilis=echar las bilis, echar el estómago, vaciar el estómago, devolver la comida, devolver la cena, "
    "expulsar, expulsar la comida, lanzar, provocar, volver, volver el estómago, "
    "hacer una pota, echar hasta la leche que mamaste=echar hasta la leche que mamó, vomitera, vómito=vómitos, "
    "abrazar el váter=abrazar la taza=abrazar el inodoro, echar por la boca, soltar la pota, devolver hasta la primera papilla",
 3: "echar los higadillos=echar hasta los higadillos, echar los hígados por la boca, buitrear, gormar, trasbocar, echar hasta la primera leche, echarlo todo=echar todo",
 4: "",
 5: "",
},
"tiene_punta": {
 1: "lápiz=lápices=lapicero, cuchillo=cuchillos, aguja=agujas, flecha=flechas, lanza, espada, alfiler=alfileres, clavo=clavos, "
    "tijeras, bolígrafo=boli, chincheta=chinchetas, nariz, lengua, dedo=dedos, tenedor, estrella, pirámide, montaña=pico, cuerno=cuernos, "
    "iceberg, cohete, zapato=zapatos",
 2: "punzón, sacapuntas, compás=compás de dibujo, rotulador, pluma=pluma estilográfica, cincel, destornillador, taladro=broca, sierra, hacha, "
    "navaja, puñal, daga, florete, sable, estoque, bayoneta, arpón, tridente, jabalina, dardo=dardos, bala=balas, proyectil, misil, torpedo, "
    "tornillo=tornillos, punta=puntas, grapa, aguja de coser, aguja de tejer, ganchillo, jeringuilla=jeringa, "
    "cuerno de rinoceronte, colmillo=colmillos, diente=dientes, garra=garras, uña=uñas, espina=espinas, aguijón, pico de pájaro, "
    "rosal=rosa, cactus, erizo, puercoespín, castaña=erizo de castaña, piña, "
    "lengua de serpiente, oreja de elfo=orejas puntiagudas, gorro de bruja=sombrero de bruja, cucurucho, cono, gorro de cumpleaños, "
    "capirote, mitra, corona, torre, campanario, aguja de catedral, obelisco, rascacielos, iglesia=torre de iglesia, Torre Eiffel, "
    "tejado=tejado a dos aguas, volcán, monte, cerro, punta de la lengua, punta del pie=puntas de los pies, "
    "zapatilla de ballet=puntas de ballet, bota de cowboy=botas camperas, tacón de aguja=tacón, "
    "barco=proa, avión=morro, cohete espacial, cuello de camisa=cuello, pañuelo, "
    "triángulo, rombo, estrella de mar, pincel, pelo=puntas del pelo, bigote, perilla, barba, "
    "zanahoria, cuerno de unicornio=unicornio, chile=guindilla, espárrago, pimiento, plátano, "
    "croissant=cruasán, cucurucho de helado, nacho=nachos, Doritos, porción de pizza=trozo de pizza=pizza, sándwich en triángulo, "
    "lima de uñas, pinzas, cortaúñas, palillo=palillos, brocheta, pincho=pinchos, espetón, banderilla, "
    "estaca, piqueta, pica, piolet, rastrillo, horca=horquilla, pala, arado=reja, alambre de espino=alambre de púas, "
    "valla, espuela=espuelas, flecha de señal=señal, aguja del reloj=manecillas=reloj, brújula, veleta, "
    "alfiler de corbata, broche, pendiente=pendientes, imperdible, anzuelo, grapadora, abrecartas, "
    "lápiz de ojos=delineador, pintalabios=barra de labios, eyeliner, picahielos, cuchilla, bisturí",
 3: "buril, lezna, gubia, granete, berbiquí, barrena, sacabocados, estilete, lanceta, trocar, "
    "aguja de acupuntura, aguja de tatuar=máquina de tatuar, piercing, tachuelas=tachuela, remache, escarpia, alcayata, "
    "punta de diamante, cortavidrios, cúter=cutter, aguja de sutura, tenedor de trinchar=trinchador, "
    "estalactita, estalagmita, carámbano, aguja de pino=pinocha, hoja de acebo=acebo, cardo, ortiga, zarza, chumbera, "
    "pez espada, narval, pez sierra, marlín, pez aguja, colibrí, pájaro carpintero, garza, cigüeña, "
    "erizo de mar, escorpión, avispa, abeja, mosquito, rinoceronte, ciervo=cuerna=astas, toro, cabra, "
    "aguja gótica, pináculo, chapitel, flecha de la catedral, minarete=alminar, pagoda, pararrayos, antena, "
    "Burj Khalifa, Empire State, Sagrada Familia, pirámide del Louvre, Big Ben, Giralda, "
    "cometa, estrella fugaz, luna creciente=cuernos de la luna, rayo, "
    "cabo=punta de tierra, península, punta de flecha, sílex, hacha de piedra, "
    "bisel, gancho, garfio, ancla, rejón, puya, aguijada, chuzo, alabarda, partesana, "
    "shuriken=estrella ninja, kunai, sai, katana, cimitarra, machete, kukri, tomahawk, ballesta=virote, "
    "lápiz de carpintero, portaminas, minas, punta de bolígrafo, plumín, punta de rotulador, pluma de ave, "
    "zapato de bufón, babuchas, zapato de punta, gorro de elfo, gorro de Papá Noel, gorro de pitufo, "
    "cucurucho de papel, embudo, cono de tráfico, punta del iceberg, punta de lanza, codo, barbilla, "
    "cursor del ratón=cursor=puntero, puntero láser, nabo, rábano, cuerno de la abundancia, signo de mayor que, "
    "aguja de crochet, aguja de bordar, aguja de lana, aguja de colchonero, ganzúa, sonda, escalpelo, espadín, "
    "colmillo de narval, cuerno de alce, Picos de Europa, Aneto, Teide, Mulhacén, Cervino=Matterhorn, Everest, Mont Blanc, "
    "Pinocho=nariz de Pinocho, Maléfica, orejas de Batman=Batman, orejas de Spock=Spock, Legolas, "
    "pica=picas de la baraja, diamante, pirámides de Egipto=pirámides de Giza, zigurat, tipi=tienda india, tienda de campaña",
 4: "",
 5: "",
},
"cancion_enrique": {
 1: "Bailando=Bailando (English version)=Bailando English, Hero=Héroe, Escape=Escapar, Duele el corazón, Súbeme la radio, El perdedor, Experiencia religiosa=Experiencia, "
    "Bailamos, Tonight=Tonight (I'm Lovin' You)=Tonight I'm Lovin You=Tonight (I'm Fuckin' You), I Like It, Loco, Si tú te vas",
 2: "Rhythm Divine=Ritmo total, Be with You=Sólo me importas tú, Ring My Bells, Do You Know=Do You Know (The Ping Pong Song)=The Ping Pong Song, "
    "Dirty Dancer, Nunca te olvidaré, Enamorado por primera vez, Por amarte, Trapecista, Lloro por ti, Dímelo, "
    "Alguien soy yo, Dónde están corazón, Cuando me enamoro, No llores por mí, Esperanza, "
    "Sólo en ti, Miente, Quizás, Para qué la vida, Mentiroso, Addicted, Not in Love, "
    "Takin' Back My Love=Taking Back My Love, Somebody's Me, Love to See You Cry, Don't Turn Off the Lights=No apagues la luz, "
    "Sad Eyes, Could I Have This Kiss Forever, Push, Away, Heartbeat, Tired of Being Sorry, Finally Found You, I'm a Freak, "
    "Noche y de día, El baño, Nos fuimos lejos, Move to Miami, Me pasé, No me digas que no, "
    "Después que te perdí, Lluvia cae, Maybe, Ayer, Let Me Be Your Lover, There Goes My Baby, Turn the Night Up, Heart Attack",
 3: "Muñeca cruel, Inolvidable, Al despertar, Volveré, Marta, Mamacita, Pienso en ti, Love 4 Sale, Don't You Forget About Me",
 4: "",
 5: "",
},
"personaje_barriosesamo": {
 1: "Epi, Blas, Coco, Triki=el monstruo de las galletas=monstruo de las galletas=Cookie Monster, Elmo, Espinete, Don Pimpón, "
    "Gustavo=la rana Gustavo=rana Gustavo=Kermit, Óscar=Óscar el gruñón=el gruñón, Conde Draco=el Conde=Count von Count",
 2: "Epi y Blas, Big Bird=el pájaro amarillo=pájaro amarillo, Abelardo=Abelardo Montoya, Caponata, Perezgil, Chema=Chema el panadero, "
    "Bluki, Gaspar, Zoe=Zoé, Rosita, Abby Cadabby=Abby, Telly=Telly Monster, Snuffy=Snuffleupagus=Señor Snuffleupagus, "
    "Super Coco=SuperCoco=Supercoco=Super Grover, Osito=Baby Bear, Bert=Beto, Ernie=Enrique, Grover, Herry=Herry Monster, "
    "Lola, Pancho Contreras=Pancho, Julia, Señor Hooper=el señor Hooper, Gordon, Susan, María, Luis, Bob, Linda, Alan, Chris, "
    "Gina, Gabi, Miles, Murray, Dorothy=el pez de Elmo, Señor Noodle=Mr. Noodle, Slimey=la lombriz de Óscar, Grundgetta, "
    "Monstruo de dos cabezas=Two-Headed Monster, Hoots=Hoots el búho, Sherlock Hemlock, Guy Smiley, Prairie Dawn, Frazzle, "
    "Roosevelt Franklin, Barkley, Lefty, Bruno=Bruno el basurero, Elmo's World=el mundo de Elmo",
 3: "Gonger, Tango, Ji-Young, Wes, Elijah, Raya, Leela, Nina, Rudy, Natasha=Baby Natasha, Sully, Forgetful Jones, Placido Flamingo, "
    "Benny Rabbit, Biff, Little Bird, Yip Yips=los marcianos=marcianos, Alice Snuffleupagus, Mumford, Don Music, Simon Soundman, "
    "Captain Vegetable, Olivia, Papá Oso=Papa Bear, Mamá Osa=Mama Bear, Curly Bear, Granny Bird, Herbert Birdsfoot, Sam the Robot, "
    "Fat Blue=Mr. Johnson",
 4: "",
 5: "",
},
"ciudad_rioja": {
 1: "Logroño, Calahorra, Haro, Arnedo, Nájera, Santo Domingo de la Calzada=Santo Domingo, Alfaro, Ezcaray, "
    "San Millán de la Cogolla=San Millán, Lardero, Villamediana de Iregua=Villamediana, Cervera del Río Alhama=Cervera",
 2: "Autol, Pradejón, Rincón de Soto, Navarrete, Fuenmayor, Cenicero, Albelda de Iregua=Albelda, Nalda, "
    "Aldeanueva de Ebro=Aldeanueva, Quel, San Asensio, Briones, Casalarreina, Anguiano, Ortigosa de Cameros=Ortigosa, "
    "Torrecilla en Cameros=Torrecilla, Arnedillo, Enciso, Munilla, Viniegra de Abajo, Viniegra de Arriba, Villoslada de Cameros=Villoslada, "
    "Lumbreras=Lumbreras de Cameros, Pradillo, Viguera, Islallana, Entrena, Alberite, Agoncillo, Arrúbal, Murillo de Río Leza=Murillo, Ribafrecha, "
    "Ausejo, Alcanadre, Tudelilla, Igea, Cornago, San Vicente de la Sonsierra=San Vicente, Ábalos, Briñas, Ollauri, Sajazarra, "
    "Cuzcurrita de Río Tirón=Cuzcurrita, Baños de Río Tobía, Badarán, Berceo, Cañas, Uruñuela, Huércanos, Azofra, Grañón, "
    "Valgañón, Ojacastro, Santurde de Rioja=Santurde, Treviana, Tirgo, Anguciana, Gimileo, Rodezno, Sotés, Medrano, Clavijo, Sorzano, "
    "Ocón, Galilea, Herce, Préjano, Grávalos, Aguilar del Río Alhama, Bergasa, Corera, El Redal, Tricio, Arenzana de Abajo, "
    "Bobadilla, Tobía, Matute, Camprovín, Pedroso, Manjarrés, Hormilla, Hervías, Bañares, Cirueña",
 3: "Arenzana de Arriba, Alesanco, Alesón, Cárdenas, Estollo, Torrecilla sobre Alesanco, Bezares, Castroviejo, Santa Coloma, "
    "Cordovín, Castañares de Rioja, Ciriñuela, Zarratón, Corporales, Villarta-Quintana, Zorraquín, Pazuengos, Santurdejo, "
    "Manzanares de Rioja, Villalobar de Rioja, Leiva, Tormantos, Herramélluri, Ochánduri, Foncea, Fonzaleche, Villaseca=Villaseca de Rioja, "
    "Galbárruli, Cellorigo, Torremontalbo, Hormilleja, Ventosa, Daroca de Rioja, Sojuela, Hornos de Moncalvillo, Nestares, "
    "Pinillos, Gallinero de Cameros, Terroba, Soto en Cameros, Trevijano, Leza de Río Leza, Jalón de Cameros, Cabezón de Cameros, "
    "Laguna de Cameros, Hornillos de Cameros, Almarza de Cameros, Rabanera, Ajamil, Torre en Cameros, Muro en Cameros, "
    "San Román de Cameros, Santa Engracia del Jubera, Lagunilla del Jubera, Robres del Castillo, Bergasillas Bajera, "
    "Santa Eulalia Bajera, Valverde, Inestrillas, Navajún, Cabretón, Rincón de Olivedo, Villarroya, Muro de Aguas, "
    "Mansilla de la Sierra, Canales de la Sierra, Villavelayo, Brieva de Cameros, Ventrosa, "
    "El Rasillo de Cameros, Villanueva de Cameros, Zaldierna, Villar de Torre, Villarejo, Turruncún, Castilseco, Cidamón, Varea, El Cortijo",
 4: "Ledesma de la Cogolla, Villaverde de Rioja, El Horcajo, San Andrés de Cameros, Larriba, Treguajantes, "
    "Ambasaguas, Valdeosera, Montalvo en Cameros, Luezas, Diustes, Torremuña, Valdeperillo, Zenzano, Santa María en Cameros, "
    "Rivas de Tereso, Peciña",
 5: "",
},
"animal_hiberna": {
 1: "oso=osos, marmota=marmotas, lirón=lirones, erizo=erizos, murciélago=murciélagos, ardilla=ardillas, tortuga=tortugas, serpiente=culebra=serpientes=culebras, rana=ranas, sapo=sapos, oso pardo, oso negro, lagarto=lagartos",
 2: "oso polar, oso grizzly=grizzly, lirón careto, lirón gris, ardilla terrestre, ardilla listada=chipmunk, "
    "perrito de las praderas, marmota alpina, hámster, tejón, mapache, mofeta=zorrillo, caracol, babosa, "
    "lagartija, salamandra, tritón, víbora, galápago, tortuga de tierra, tortuga mora, tortuga mediterránea, "
    "mariquita, abejorro, avispa=avispa reina, mariposa, mosca, mosquito, araña, escarabajo, hormiga=hormigas, "
    "murciélago de herradura, murciélago orejudo, colibrí, chotacabras, carpa, rana de bosque, rana arbórea, "
    "caimán=aligátor, cocodrilo, gecko=salamanquesa, eslizón, lución, culebra de escalera, culebra bastarda, "
    "lagarto ocelado, lagarto verde, víbora hocicuda, áspid, serpiente de cascabel=cascabel, equidna, tenrec, lémur enano=lémur",
 3: "lémur enano de cola gruesa, chotacabras de Nuttall, ardilla de tierra ártica, suslik, lirón enano, "
    "muscardino, ratón saltador, jerbo, hámster europeo, erizo europeo, erizo moruno, "
    "murciélago enano, murciélago ratonero, nóctulo, murciélago de cueva, pipistrelo, "
    "tortuga de caja, tortuga pintada, tortuga mordedora, galápago europeo, galápago leproso, tortuga de Florida, "
    "rana bermeja, rana común, sapo partero, sapo corredor, sapo común, sapillo, gallipato, "
    "salamandra común, tritón jaspeado, tritón alpino, culebra de collar, culebra viperina, víbora de Seoane, "
    "mariposa limonera, mariposa pavo real, vanesa, mariquita de siete puntos, abejorro reina, avispón, crisopa, "
    "garrapata, lombriz, cochinilla, ciempiés, escorpión, tarántula, oso de Kodiak, oso tibetano, marmota canadiense, "
    "zarigüeya pigmea, monito del monte, equidna de hocico corto, lagarto de Schreiber, lagartija ibérica, lagartija colilarga, "
    "eslizón ibérico, culebra lisa, culebrilla ciega, rana de San Antonio, ranita meridional, sapo de espuelas, sapillo pintojo, salamandra rabilarga",
 4: "",
 5: "",
},
"en_restaurante": {
 1: "mesas=mesa, sillas=silla, camarero=camareros=camarera=camareras, carta=menú=la carta, cocinero=chef=cocineros, cocina, "
    "platos=plato, cubiertos, tenedor=tenedores, cuchillo=cuchillos, cuchara=cucharas, servilletas=servilleta, mantel=manteles, vasos=vaso, copas=copa, comida, "
    "cuenta=la cuenta, propina, clientes=cliente=comensales=gente, baño=baños=servicios=aseos, barra, vino, agua, pan",
 2: "maître=maitre=metre, jefe de sala, sumiller=sommelier, ayudante de cocina=pinche, friegaplatos=lavaplatos, encargado, dueño, "
    "recepción=recepcionista, reserva=reservas=libro de reservas, menú del día, carta de vinos, carta de postres, postre=postres, "
    "entrantes=entrante, primer plato=primero, segundo plato=segundo, café, cerveza, refrescos, botella=botellas, jarra, "
    "aceite=aceitera, vinagre, sal=salero, pimienta=pimentero, vinagreras, palillos=palillero, servilletero, cesta del pan=panera, "
    "bandeja=bandejas, mantel individual=mantelito=mantelitos, platos llanos, platos hondos, plato de postre, cucharilla, cuchillo de carne, "
    "copa de vino, copa de agua, decantador, sacacorchos, cubitera=hielo, terraza, comedor, sala, reservado, "
    "ventanas, cortinas, cuadros, plantas, flores, velas, lámparas=luces, música=música de fondo, televisión=tele, "
    "datáfono=TPV, caja=caja registradora, ticket=tique, factura, horno, fogones, freidora, plancha, nevera=cámara frigorífica, "
    "lavavajillas, campana extractora, delantal, gorro de cocinero, uniforme, perchero, trona, aire acondicionado, calefacción, "
    "hoja de reclamaciones, extintor, salida de emergencia, cartel de abierto, escaparate, puerta, entrada, "
    "mostrador, cafetera, grifo de cerveza=tirador, vitrina, tapas, raciones, aperitivo, pincho, ensalada, sopa, carne, pescado, "
    "pasta, pizza, arroz, paella, marisco, hamburguesa, lista de espera=cola, niños, cumpleaños, cena, almuerzo, "
    "desayuno, brunch, código QR=QR, comanda=libreta, bolígrafo, estrellas Michelin=estrella Michelin=Michelin=guía Michelin, "
    "crítico gastronómico, wifi, enchufe, aparcacoches",
 3: "office, pase=el pase, jefe de partida, segundo de cocina=sous chef, repostero=pastelero, barman=bartender, "
    "runner, ayudante de camarero, cocina abierta=cocina vista, bodega, cava, vinoteca, chimenea, acuario=pecera=vivero de marisco, "
    "langostas vivas, horno de leña, parrilla, brasa, salamandra, abatidor, roner, Thermomix, sifón, "
    "nitrógeno líquido, menú degustación, maridaje, aperitivo de la casa=cortesía de la casa, chupito=chupitos=chupito de la casa, "
    "orujo, licor de hierbas, petit fours, sorbete, pan de la casa, mantequilla, aceite de oliva, aceitunas, picos=regañás, "
    "ticket de cocina, campana de servicio=timbre, cristalería, vajilla, cubertería, mantelería, "
    "carro de postres, carro de quesos, carrito, lámpara de calor, calientaplatos, cloche=campana de plato, salsera, sopera, "
    "fuente=fuentes, cazuela de barro, paellera, tabla de quesos, tabla de embutidos, tenazas, pinzas de marisco, "
    "babero de marisco, lavadedos=cuenco de agua con limón, toallitas, palillos chinos, cucharón, cazo, "
    "carta de alérgenos=alérgenos, menú infantil, menú sin gluten, menú vegano, cartel de reservado, "
    "libro de visitas, fotos de famosos, mural, espejos, bombillas, guirnaldas, "
    "inspector de sanidad=inspección de sanidad, Glovo, Just Eat, Uber Eats, comida para llevar=para llevar, táper=tupper, bolsas, "
    "El Tenedor=TheFork, reseñas, TripAdvisor, soles Repsol=sol Repsol=guía Repsol, show cooking, karaoke, mariachis, tuna, guitarrista, "
    "pajarita, chaleco, libreta de pedidos, PDA, tablet de comandas=tablet",
 4: "plongeur, garde manger=cuarto frío, partida de carnes, partida de pescados, partida de salsas, saucier, "
    "rôtisseur, entremetier, commis, chef de rang, mesa del chef=chef's table, tabla de cortar, mandolina, "
    "Pacojet, Josper, horno de convección, horno mixto, gratinadora, marmita, sartén, wok, robot de cocina, "
    "cava de puros=humidor, carro de licores, gueridón, flambeado, servicio a la rusa, servicio a la francesa, "
    "servicio a la inglesa, emplatado, amuse-bouche, prepostre, mignardises",
 5: "",
},
})

MANO.update({
"forma_mentira": {
 1: "trola=trolas=trolazo, bola=bolas=bolaza=bolazo, embuste=embustes, cuento=cuentos, farol=tirarse un farol, patraña=patrañas, bulo=bulos, "
    "mentirijilla=mentirilla=mentirijillas, engaño, falsedad, invento=invención, fake=fake news=noticias falsas=noticia falsa, mentira piadosa",
 2: "camelo, milonga=milongas=contar milongas, cuento chino, película=montarse una película, historia=historias=historieta, "
    "fantasmada=fantasmadas, fanfarronada, farsa, montaje, paparrucha=paparruchas, infundio, calumnia, difamación, falacia, filfa, "
    "mentira blanca, media verdad, mentira gorda=mentirota=bola como una casa, mentira podrida, falso testimonio, perjurio, "
    "posverdad, desinformación, hoax, leyenda urbana, mito, ficción, fábula, fantasía, cuento de hadas, cuento de viejas, "
    "excusa, pretexto, engañifa, trampa, chamullo, chisme falso, rumor, "
    "teatro=puro teatro, paripé=hacer el paripé, pantomima, enredo, embrollo, artimaña, argucia, ardid, triquiñuela, "
    "pegote=tirarse un pegote, tirarse el moco, decir mentiras=mentir, faltar a la verdad, bluf=bluff, fraude",
 3: "trápala, embeleco, superchería, impostura, fingimiento, simulación, mendacidad, falsía, añagaza, fullería, embaucamiento, "
    "gazapo, trufa, pajarota=pajarotada, macana, guayaba, inexactitud",
 4: "andrómina, arana, bernardina, volandera, borrego",
 5: "",
},
"tiene_helice": {
 1: "avión=aviones, helicóptero=helicópteros, barco=barcos, ventilador=ventiladores, molino=molino de viento=molinos=molinos de viento, "
    "aerogenerador=molino eólico=aerogeneradores=molinos eólicos, dron=drones, submarino, lancha=lancha motora, avioneta, batidora, motor fueraborda=fueraborda, yate",
 2: "hidroavión, avión de hélice, ultraligero, autogiro=girocóptero, zepelín=dirigible, aerodeslizador=hovercraft, "
    "hidrodeslizador=aerobote, paramotor, moto de agua=moto acuática=jet ski, ferry, transatlántico, crucero, buque, petrolero, carguero, "
    "portaaviones, fragata, pesquero=barco de pesca, remolcador, zodiac, velero, barco de vapor, torpedo, batiscafo, "
    "ventilador de techo, ventilador de pie, ventilador de mano=ventilador portátil, ventilador del ordenador, "
    "extractor=extractor de humos, campana extractora=campana, aire acondicionado, secador=secador de pelo, secamanos, "
    "calefactor=termoventilador=estufa de aire, horno=horno con ventilador, aspiradora, deshumidificador, purificador de aire=purificador, "
    "ordenador=PC=CPU=torre, portátil, consola=PlayStation=PS5=Xbox, tarjeta gráfica, coche=radiador del coche, turbina, "
    "motor de avión, turbohélice, molinillo=molinillo de viento, gorro con hélice=gorra con hélice, helicóptero de juguete, "
    "gorrocóptero=Doraemon, Inspector Gadget, Karlsson del tejado=Karlsson, Spitfire, Cessna, Canadair=hidroavión de bomberos, "
    "Hércules=C-130, A400M, avión de la Segunda Guerra Mundial, "
    " ventilador industrial, túnel de viento",
 3: "ala delta motorizada, paratrike, helicóptero de rescate, ambulancia aérea, Osprey=V-22, "
    "hidroala, kayak a pedales, propulsor submarino=scooter submarino, vehículo submarino, "
    "trimotor, bimotor, cuatrimotor, Junkers, Fokker, Dornier, Antonov, Twin Otter, ATR, Dash 8, Avro, Bombardier Q400, "
    "anemómetro, turbocompresor=turbo, compresor, bomba de agua, "
    "ventilador de la fuente de alimentación, disipador, refrigeración líquida, fuente de alimentación, "
    "torre de refrigeración, generador eólico, ventilador de terraza=nebulizador, peonza voladora, "
    "Pegaso de la DGT, turbina hidráulica, "
    "bombardero, caza, Cierva=autogiro de La Cierva",
 4: "hélice de paso variable, propulsor de proa=hélice de proa, timón activo, azipod, "
    "hélice contrarrotativa, rotor, rotor de cola, ducted fan, impulsor, aerogenerador marino, eólica marina",
 5: "",
},
"cancion_hombresg": {
 1: "Devuélveme a mi chica=Sufre mamón, Venecia, Marta tiene un marcapasos=Marta, Te quiero, Visite nuestro bar, Voy a pasármelo bien, Indiana",
 2: "Temblando, El ataque de las chicas cocodrilo, Hace un año, Dejad que las niñas se acerquen a mí, Un par de palabras, Nassau, "
    "Lo noto, En la playa, La cagaste Burt Lancaster=La cagaste, Chico tienes que cuidarte, Dulce Belén, Por qué no ser amigos, "
    "Un minuto nada más, Si no te tengo a ti",
 3: "",
 4: "",
 5: "",
},
"personaje_gru": {
 1: "Gru=Felonius Gru, Minions=minion=los minions, Kevin, Stuart, Bob, Margo, Edith, Agnes, Dr. Nefario=Nefario=doctor Nefario, "
    "Lucy=Lucy Wilde, Vector",
 2: "El Macho=Eduardo=Eduardo Pérez, Dru, Balthazar Bratt=Bratt, Scarlet Overkill=Scarlet, Herb=Herb Overkill, Gru Jr.=Gru Junior=bebé de Gru, "
    "Maxime Le Mal=Maxime, Valentina, Poppy=Poppy Prescott, Kyle=perro de Gru=el perro de Gru, Marlena=madre de Gru=mamá de Gru, Sr. Perkins=Perkins, "
    "Silas Ramsbottom=Silas, Antonio, Fritz, Dave, Jerry, Carl, Phil, Tim, Mel, Norbert, Otto, minion morado=minions morados=minions malvados, "
    "Wild Knuckles, Belle Bottom, Jean-Clawed, Svengeance, Nun-chuck, Stronghold, Los Salvajes Seis=Vicious 6, Master Chow, Miss Hattie=señorita Hattie, Walter Nelson, Madge Nelson, Binky Nelson",
 3: "Mega Minions=megaminions, Jillian, Shannon, Fred McDade, "
    "",
 4: "",
 5: "",
},
"ciudad_reinounido": {
 1: "Londres=London, Mánchester=Manchester, Liverpool, Edimburgo=Edinburgh, Glasgow, Birmingham, Oxford, Cambridge, Brighton, "
    "Bristol, Leeds, Belfast, Cardiff, Newcastle, York",
 2: "Sheffield, Croydon, Nottingham, Southampton, Bath, Leicester, Aberdeen, Plymouth, Portsmouth, Dover, Canterbury, Windsor, "
    "Stratford-upon-Avon=Stratford, Swansea, Bournemouth, Blackpool, Norwich, Coventry, Wolverhampton, Sunderland, Middlesbrough, "
    "Hull=Kingston upon Hull, Bradford, Derby, Stoke=Stoke-on-Trent, Reading, Luton, Watford, Ipswich, Exeter, Inverness, Dundee, "
    "Stirling, St Andrews=Saint Andrews, Londonderry=Derry, Salisbury, Winchester, Chester, Lancaster, Durham, Bolton, Wigan, Burnley, "
    "Blackburn, Preston, Huddersfield, Milton Keynes, Cheltenham, Gloucester, Newport, Wrexham, Perth, "
    " Grimsby, Scarborough, Whitby, Torquay, "
    "Penzance, Saint Ives=St Ives, Truro, Eastbourne, Hastings, Margate, Southend=Southend-on-Sea, Colchester, Chelmsford, "
    "Bedford, Slough, Guildford, Crawley, Basingstoke, Swindon, Walsall, West Bromwich, Shrewsbury, Stockport, Salford, Oldham, "
    "Rochdale, Warrington, Birkenhead, Southport, Harrogate, Lincoln, Peterborough, Northampton, Worcester, Hereford, Bangor, "
    "Llandudno, Aberystwyth, Paisley, Kilmarnock, Oban, Fort William, Ely, St Albans=Saint Albans, Lichfield, Glastonbury, Wells, "
    "Barnsley, Rotherham, Doncaster, Wakefield, Carlisle, Kendal, Keswick, Windermere, Gateshead, Bury",
 3: "Armagh, Lisburn, Newry, Coleraine, Omagh, Enniskillen, Portrush, Ballymena, Larne, Newtownabbey, "
    "Livingston, Falkirk, Motherwell, Hamilton, East Kilbride, Cumbernauld, Ayr, Dumfries, Kirkcaldy, Dunfermline, Montrose, Arbroath, "
    "Elgin, Nairn, Thurso, Wick, Kirkwall, Lerwick, Stornoway, Portree, Pitlochry, Aviemore, Greenock, Peterhead, Fraserburgh, "
    "Tenby, Holyhead, Caernarfon, Conwy, Merthyr Tydfil, Llanelli, Neath, Port Talbot, Bridgend, Pontypridd, Barry, Rhyl, Brecon, "
    "Hay-on-Wye, Carmarthen, Pembroke, St Davids=Saint Davids, Penrith, Barrow-in-Furness, Workington, Whitehaven, Morecambe, "
    " Lytham St Annes, Chorley, Accrington, Macclesfield, Crewe, Nantwich, Telford, Kidderminster, Redditch, "
    "Nuneaton, Rugby, Leamington Spa, Warwick, Kenilworth, Banbury, Bicester, Abingdon, Henley-on-Thames=Henley, Maidenhead, Eton, "
    "Ascot, Epsom, Bracknell, Woking, Reigate, Dorking, Horsham, Chichester, Worthing, Bognor Regis, Hove, Lewes, Tunbridge Wells, "
    "Maidstone, Rochester, Chatham, Gillingham, Folkestone, Ramsgate, Broadstairs, Whitstable, Faversham, Ashford, Sevenoaks, "
    "Basildon, Harlow, Stevenage, Hemel Hempstead, Hatfield, Welwyn Garden City, Letchworth, Hitchin, Aylesbury, High Wycombe, "
    "Newbury, Andover, Poole, Weymouth, Dorchester, Yeovil, Taunton, Bridgwater, Weston-super-Mare, Cheddar, Frome, Trowbridge, "
    "Chippenham, Cirencester, Stroud, Tewkesbury, Evesham, Malvern, Ludlow, Bridgnorth, Leominster, Ross-on-Wye, Monmouth, "
    "Chepstow, Barnstaple, Bideford, Ilfracombe, Newquay, Falmouth, St Austell, Bodmin, Launceston, Tintagel, Padstow, Torbay, "
    "Paignton, Exmouth, Dartmouth, Totnes, Newton Abbot, Tiverton, King's Lynn, Great Yarmouth, Lowestoft, Cromer, Thetford, "
    "Bury St Edmunds, Sudbury, Felixstowe, Huntingdon, St Neots, Wisbech, Boston, Skegness, Grantham, Stamford, Spalding, Louth, "
    "Scunthorpe, Gainsborough, Mansfield, Newark, Worksop, Chesterfield, Buxton, Matlock, Bakewell, Burton upon Trent=Burton, Stafford, "
    "Tamworth, Cannock, Leek, Uttoxeter, Loughborough, Hinckley, Melton Mowbray, Market Harborough, Corby, Kettering, Wellingborough, "
    "Halifax, Keighley, Skipton, Ilkley, Ripon, Knaresborough, Selby, Beverley, Bridlington, Goole, Northallerton, Darlington, "
    "Hartlepool, Stockton-on-Tees, Redcar, Consett, Hexham, Morpeth, Berwick-upon-Tweed=Berwick, Alnwick, Bamburgh, "
    "Tynemouth, South Shields, North Shields, Jarrow, Washington, Huyton, St Helens, Widnes, Runcorn, Ellesmere Port, Wallasey, "
    "Leigh, Bootle, Formby, Ormskirk, Skelmersdale, Altrincham, Sale, Stretford, Ashton-under-Lyne, Stalybridge, "
    "Hyde, Glossop, Dudley, Solihull, Sutton Coldfield, Bromsgrove, Halesowen, Stourbridge, Oldbury, Smethwick",
 4: "",
 5: "",
},
"animal_australia": {
 1: "canguro=canguros, koala=koalas, ornitorrinco=ornitorrincos, emú, cocodrilo, wombat=uombat, dingo, demonio de Tasmania=diablo de Tasmania, "
    "ualabí=walabi=wallaby=ualabíes=wallabies, cacatúa=cacatúas, equidna, kookaburra=cucaburra, tiburón=tiburón blanco",
 2: "casuario, periquito, cacatúa galerita, cacatúa rosa=galah, cacatúa ninfa=ninfa=carolina, loro, cisne negro, pitón, serpiente marrón, "
    "taipán, cocodrilo de agua salada=cocodrilo marino, lagarto de gorguera=clamidosaurio, diablo espinoso=moloch, "
    "araña de embudo=araña de tela de embudo, araña de espalda roja=viuda negra australiana=viuda negra=redback, araña=arañas, serpiente=serpientes, medusa=medusas, "
    "avispa de mar=medusa avispa de mar=medusa de caja=cubomedusa, irukandji=medusa irukandji, pez piedra, pulpo de anillos azules, "
    "raya, mantarraya=manta raya, tiburón tigre, tiburón ballena, ballena jorobada, delfín, dugongo, pingüino azul=pingüino pequeño=pingüino enano, "
    "tigre de Tasmania=tilacino=lobo de Tasmania, zarigüeya=possum=pósum, falangero, petauro del azúcar=sugar glider=petauro, quokka, "
    "numbat, bilby=bilbi, wallaroo, canguro rojo, canguro gris, conejo, dromedario=camello, sapo de caña=sapo marino=sapo gigante, "
    "varano=goanna, ave lira=pájaro lira, lori arcoíris=loris arcoíris, tortuga, tortuga marina, tortuga boba, tortuga verde, "
    "pez payaso=Nemo, lagarto de lengua azul=escinco de lengua azul, diamante mandarín, diamante de Gould, rosella, "
    "cacatúa negra, quol=quoll=gato marsupial, bandicut, ualabí de las rocas, canguro arborícola, pelícano, pelícano australiano, "
    "ibis, brolga, jabirú, cocodrilo de agua dulce, serpiente tigre, víbora de la muerte, serpiente de mar, araña cazadora=huntsman, "
    "araña lobo, foca, lobo marino=león marino, búho, mosca, termita=termitas, hormiga, hormiga verde, cucaracha, caracol, "
    "murciélago, zorro volador=murciélago de la fruta, mosquito",
 3: "potoroo, pademelón, rata canguro, topo marsupial, planigale, cúscus=cuscús, dasiuro, antequino, ratón marsupial, "
    "pez pulmonado australiano=pez pulmonado, barramundi, dragón de mar foliáceo=dragón de mar, caballito de mar, pez globo, "
    "tiburón alfombra=wobbegong, tiburón de Port Jackson, mero, morena, peregrino, pez loro, pez ángel, "
    "chorlito, martín pescador, ave del paraíso=riflero, ave glorieta=pájaro glorieta=pergolero, talégalo, "
    "cucal faisán, mielero, pardalote, maluro=ratona azul, petirrojo australiano, urraca australiana=urraca, "
    "cuervo, currawong, emú de la isla Canguro, pato rosado, ganso australiano=ganso de Cereopsis, "
    "cotorra=perico, cacatúa de moño amarillo, cacatúa de Banks, loro nocturno, "
    "galápago, tortuga de cuello largo, tortuga de nariz de cerdo, gecko, escinco, lagarto, "
    " ciempiés, escorpión, garrapata, saltamontes, langosta, cigarra, mariposa Ulises, "
    "camello salvaje, caballo salvaje=brumby, búfalo de agua, jabalí, cerdo salvaje, zorro, gato salvaje, cabra salvaje",
 4: "bettong, ningaui, phascogale, tilacoleo, kowari, mulgara, falangero zorruno, falangero pigmeo, petauro gigante, "
    "diprotodonte, quokka de la isla Rottnest, rata de agua australiana=rakali, ratón saltador, wombat de nariz peluda, "
    "dragón barbudo=pogona, dragón de agua, varano de arena, taipán del interior, "
    "dunnart, liebre wallaby, emu-wren, podargo=podargo australiano, "
    "boobook=nínox, lechuza enmascarada, águila audaz, milano silbador, halcón peregrino",
 5: "",
},
"en_piscina": {
 1: "agua, socorrista=socorristas, toalla=toallas, bañador=bañadores, bikini=biquini, flotador=flotadores, gorro=gorro de baño=gorro de piscina, "
    "gafas=gafas de natación=gafas de bucear=gafas de buceo, cloro, trampolín=trampolines, tumbona=tumbonas=hamaca=hamacas, ducha=duchas, "
    "escalera=escalerilla=escaleras, niños, sombrilla=sombrillas, crema solar=protector solar=crema, gente, bañistas, nadadores",
 2: "churro=churros=churro de piscina, manguitos, colchoneta=colchonetas, tobogán=toboganes, vestuario=vestuarios, taquilla=taquillas, "
    "chanclas=chancletas, calles, corcheras=corchera, bordillo=borde, depuradora, skimmer, césped=hierba, piscina infantil=piscina de niños=chapoteadero, "
    "zona profunda=parte honda=parte que cubre=lo hondo, parte que no cubre=lo bajo, pelota=balón=pelota de playa, aletas, tabla=tabla de natación=tabla de corcho, "
    "pull buoy=pullbuoy, monitor=monitores, entrenador, clases de natación=cursillo=cursillo de natación, aquagym, waterpolo, saltos, "
    "plataforma de saltos=palanca, silla de socorrista, salvavidas=aro salvavidas=flotador salvavidas, botiquín, enfermería, silbato=pito, "
    "normas=cartel de normas, prohibido correr, prohibido tirarse de cabeza, pediluvio=lavapiés, bar=chiringuito=cafetería=kiosco, "
    "helados=helado, polos=polo, refrescos, máquina expendedora, entradas=entrada=abono, taquilla de entrada, torno, "
    "cronómetro=reloj, marcador, podio, azulejos, desagüe=sumidero, rejilla=rebosadero, filtro, bomba, "
    "sal, medidor de pH=pH, termómetro, lona=cubierta=cubrepiscinas, limpiafondos=robot limpiafondos, recogehojas=red, hojas, "
    "avispas, insectos=bichos, pis=pipí, tiritas, jacuzzi=hidromasaje, sauna, baño turco, chorros, cascada, piscina de olas=olas, "
    "vigilante, gafas de sol, libro=libros, revista, móvil, música, nevera=nevera portátil, táper=tupper, bocadillo=bocadillos, "
    "sandía, tortilla de patatas=tortilla, pinza de nariz=pinza para la nariz, tapones para los oídos=tapones, neopreno, "
    "bañador de competición, gorro de silicona, natación, nadar, bucear, ahogadilla=ahogadillas, "
    "sol, sombra, verano, pelo mojado, ojos rojos, hongos, flotador de donut, flotador de unicornio, flotador de flamenco, "
    "barbacoa, mesa, sillas, valla, puerta, vestuario de hombres, vestuario de mujeres, secador=secadores, perchas, "
    " carteles, cloro en los ojos, piscina cubierta, "
    "piscina municipal, piscina olímpica, piscina climatizada",
 3: "rampa, grúa=grúa elevadora=elevador para piscina, calle rápida, calle lenta, tabla de patada, palas=palas de natación=manoplas, "
    "aletas cortas, tubo de buceo=snorkel=tubo, cinturón de aquarunning, pesas acuáticas=mancuernas acuáticas, churro de aquagym, "
    "banderines=banderines de espalda, cuerda de salida falsa, placas de toque, cronometradores, juez de salida, jueces, "
    "dorsal, pódium, gradas=grada, termo, clorador salino, dosificador, floculante, alguicida, pastillas de cloro, "
    "test de cloro, sala de máquinas, foco=focos=luces subacuáticas, boquillas de impulsión, válvula selectora, "
    "contracorriente=nado contracorriente, isla, puente, playa de arena, solárium, ducha exterior, alfombrilla, "
    "hamaca balinesa, cama balinesa, toalla de microfibra, mochila, bolsa de playa, chiringuito, tumbonas de pago, "
    "hielo, cubitos, mojito, cerveza, vino de verano=tinto de verano, horchata, granizado, patatas fritas=patatas, "
    "aquapark=parque acuático, kamikaze, rio lento=río lento, lazy river, pistola de agua=pistolas de agua, globos de agua, "
    "gafas de buceo de niño, chaleco flotador, bracitos, burbuja=flotador burbuja, cinturón flotador",
 4: "",
 5: "",
},
})

MANO.update({
"forma_besar": {
 1: "morrear=morreo=morrearse=morreos, liarse=liarse con alguien, enrollarse=enrollarse con alguien, pico=piquito=dar un pico=darse un pico, "
    "dar un beso=beso=besito=besos=besitos, comer la boca=comerse la boca=comerse los morros=comer los morros, darse el lote=pegarse el lote, "
    "beso con lengua=beso francés=beso a la francesa, muerdo=darse un muerdo=dar un muerdo, pillar=pillar cacho, besuquear=besuqueo=besuquearse",
 2: "besarse, dar un morreo=pegarse un morreo, darse un beso, besar en la boca, besar en la mejilla, dar dos besos=dos besos, "
    "beso de tornillo, meter la lengua=meter lengua, beso de película, darse el filete=filete, comerse a besos, llenar de besos, "
    "beso esquimal, beso de mariposa, kiss, muá=mua=muac, besazo, beso de buenas noches, beso de despedida, beso robado, "
    "beso en la frente, besar la mano=besamanos, beso de Judas, comerse la cara, intercambiar saliva, "
    " smack, bisous=bisou",
 3: "ósculo, buz=hacer el buz, besiquear, darse el pico, pegarse el filete, rozar los labios, "
    "",
 4: "",
 5: "",
},
"tiene_correa": {
 1: "reloj=reloj de pulsera, perro=correa del perro, bolso=bolsos, mochila, cinturón, cámara=cámara de fotos, guitarra, sandalias, "
    "zapatos, motor=motor del coche=correa de distribución, coche, maleta, collar=collar de perro, casco",
 2: "guitarra eléctrica, bajo, acordeón, bandolera=bolso bandolera, riñonera, bolsa de deporte, funda del portátil=maletín, "
    "cartera=cartera del colegio, nevera portátil, termo, cantimplora, prismáticos, arnés, silla de montar, caballo=riendas=brida, "
    "bozal, gato=arnés de gato, patines=patines en línea, botas de esquí, snowboard=tabla de snowboard, casco de moto, casco de bici, "
    "gafas de esquí, aletas=aletas de buceo, gafas de buceo, crocs=zuecos, merceditas, zapatos de tacón=tacones, botas, "
    "Apple Watch=smartwatch, pulsera de actividad, cámara de vídeo, GoPro, portabebés=mochila portabebés, carrito de bebé=carrito=cochecito, "
    "silla de coche=sillita, trona, cinturón de seguridad, paracaídas, arnés de escalada, lavadora, secadora, cortacésped, "
    "moto=scooter=Vespa, alternador, cinta transportadora, máquina de coser, tocadiscos, persiana, fusil=rifle=escopeta, "
    "tambor, bombo, saxofón, bandurria, ukelele, banjo, keytar, gorra, casco de bombero, chaleco salvavidas, rodilleras, coderas, "
    "espinilleras, muñequera, perro guía, mascota, burro=mula, vaca=cencerro, látigo, maletín, "
    "funda de la cámara, bolso de mano, bolsito, cartuchera=pistolera, carcaj, vaina, escudo, "
    "mochila de hidratación, cámara réflex, maleta de cabina, trolley, monitor de frecuencia cardiaca=pulsómetro=banda de pecho",
 3: "aspiradora, motor de la lavadora, compresor, ventilador del coche, correa de accesorios, bicicleta eléctrica, "
    "cinta de correr, máquina de remo, bici estática=bicicleta estática, sierra de cinta, lijadora de banda, "
    " "
    "sujetador=sostén=tirantes, peto, mono, delantal, bañador de tirantes, vestido de tirantes, sandalias romanas, "
    " chanclas de tira, botas de montar, espuelas, polainas, sombrero=barbuquejo, casco de obra, mascarilla, "
    " collar antiparasitario, arnés de perro, correa extensible, correa retráctil, "
    " "
    "videocámara, flash, trípode, walkie-talkie=walkie, linterna, frontal=linterna frontal, "
    "cuchillo de buceo, botella de buceo, chaleco de buceo, mochila de paracaídas, casco de esgrima, guante de béisbol, "
    "guantes de boxeo, pala de pádel=raqueta de pádel",
 4: "",
 5: "",
},
"cancion_britney": {
 1: "Baby One More Time=...Baby One More Time=Baby=Hit Me Baby One More Time, Oops I Did It Again=Oops, Toxic, Womanizer, Circus, Gimme More, "
    "Everytime, Sometimes, Lucky, Stronger, I'm a Slave 4 U=I'm a Slave for You=Slave 4 U, Hold Me Closer",
 2: "Crazy=You Drive Me Crazy=(You Drive Me) Crazy, Piece of Me, Overprotected, I'm Not a Girl Not Yet a Woman, Boys, "
    "Me Against the Music, My Prerogative, Do Somethin', Radar, 3=Three, If U Seek Amy, Hold It Against Me, Till the World Ends, "
    "I Wanna Go, Criminal, Scream & Shout=Scream and Shout, Ooh La La, Work Bitch, Perfume, Make Me, Slumber Party, "
    "Born to Make You Happy, From the Bottom of My Broken Heart, Don't Let Me Be the Last to Know, I Love Rock 'n' Roll=I Love Rock and Roll, "
    "Anticipating, Outrageous, Breathe on Me, Shadow, Mind Your Business, Mood Ring, Matches",
 3: "Showdown, Unusual You, Kill the Lights, Mmm Papi, Lace and Leather, Mannequin, Blur, Alien, Body Ache, Passenger, Tik Tik Boom, "
    "Inside Out, Big Fat Bass, Trouble for Me, Gasoline, Clumsy, Cold as Fire, Dear Diary, Bombastic Love, Lonely, "
    "That's Where You Take Me, Soda Pop, E-Mail My Heart, The Beat Goes On, Thinkin' About You, Where Are You Now, "
    "Can't Make You Love Me, When Your Eyes Say It, What U See Is What U Get, Don't Go Knockin' on My Door, Cinderella, Let Me Be, "
    " Touch of My Hand, Early Mornin', Brave New Girl, "
    " Freakshow, Get Back, Heaven on Earth, Why Should I Be Sad, Hot as Ice, Ooh Ooh Baby, Toy Soldier, "
    "Out from Under, Phonography, Rock Me In, Trip to Your Heart, Seal It with a Kiss, Up n' Down, "
    "Selfish, How I Roll, Now That I Found You, Change Your Mind, It Should Be Easy, "
    " Til It's Gone, Chillin' with You, Brightest Morning Star, Private Show, Just Luv Me, Invitation, "
    "Do You Wanna Come Over, Better, Love Me Down, Coupure Électrique, Swimming in the Stars, "
    "Sweet Dreams",
 4: "",
 5: "",
},
"personaje_frozen": {
 1: "Elsa=reina Elsa, Anna=princesa Anna, Olaf=muñeco de nieve, Kristoff, Sven=reno=el reno, Hans=príncipe Hans",
 2: "Duque de Weselton=Weselton=el duque, Oaken, Gran Pabbie=Pabbie, Bulda, Malvavisco=Marshmallow, trolls=los trolls, "
    "Agnarr=rey Agnarr, Iduna=reina Iduna, Honeymaren, Ryder, teniente Mattias=Mattias, Yelena, Bruni=salamandra, "
    "Nokk=caballo de agua, Gale=espíritu del viento, gigantes de tierra=gigantes, Runeard=rey Runeard, Kai, Gerda, "
    "Snowgies=muñequitos de nieve, padres de Elsa y Anna=los reyes=padres de Elsa, espíritus del bosque, Sitron, Erik, Francis, northuldra=los northuldra",
 3: "espíritu del fuego, espíritu del agua, espíritu de la tierra, "
    "",
 4: "",
 5: "",
},
"ciudad_mexico": {
 1: "Ciudad de México=México DF=DF=CDMX=México, Guadalajara, Monterrey, Cancún, Acapulco, Tijuana, Puebla, Oaxaca, Veracruz, Mérida, "
    "Playa del Carmen, Tulum",
 2: "Puerto Vallarta, Los Cabos=Cabo San Lucas, San Cristóbal de las Casas, Ciudad Juárez=Juárez, Culiacán, Chihuahua, Toluca, León, "
    "Querétaro, Morelia, Aguascalientes, Hermosillo, Mazatlán, Saltillo, Torreón, San Luis Potosí, Zacatecas, Guanajuato, "
    "San Miguel de Allende, Cuernavaca, Taxco=Taxco de Alarcón, Durango, Tampico, Villahermosa, Campeche, Chetumal, Tuxtla Gutiérrez, Xalapa=Jalapa, "
    "Pachuca, Tlaxcala, Colima, Tepic, La Paz, Mexicali, Ensenada, Nuevo Laredo, Reynosa, Matamoros, Ciudad Victoria, Cozumel, "
    "Isla Mujeres, Valladolid, Palenque, Teotihuacán, Zihuatanejo, Ixtapa, Huatulco, Puerto Escondido, Manzanillo, Tequila, "
    "Cholula, Zapopan, Tlaquepaque, Ecatepec, Nezahualcóyotl, "
    " Bacalar, Holbox, Sayulita, Valle de Bravo",
 3: "Naucalpan, Tlalnepantla, Tonalá, Guadalupe, San Nicolás de los Garza, Apodaca, San Pedro Garza García, Santa Catarina, "
    "Irapuato, Celaya, Salamanca, Uruapan, Pátzcuaro, Zamora, Lázaro Cárdenas, Atlixco, Tehuacán, Orizaba, Córdoba, "
    "Coatzacoalcos, Poza Rica, Papantla, Tuxpan, Minatitlán, Tapachula, Comitán, Ciudad Obregón, Navojoa, Guaymas, Nogales, "
    "Los Mochis, Ciudad del Carmen, Tula, Real de Catorce, Iguala, Chilpancingo, Ciudad Madero, Monclova, Piedras Negras, "
    "Ciudad Acuña, Gómez Palacio, Lerdo, Fresnillo, Delicias, Cuauhtémoc, Parral=Hidalgo del Parral, Creel, Ojinaga, "
    "San José del Cabo, Loreto, Todos Santos, Rosarito, Tecate, San Felipe, Puerto Peñasco, Álamos, Bahía de Banderas, "
    "Nuevo Vallarta, Puerto Morelos, Akumal, Mahahual, Izamal, Progreso, Tizimín, Motul, "
    "Comalcalco, Cárdenas, Juchitán, Salina Cruz, Tehuantepec, Mitla, Huajuapan, Tuxtepec, Pochutla, Mazunte, Zipolite, "
    " Tepoztlán, Cuautla, Jiutepec, Texcoco, Chalco, Ixtapaluca, Chimalhuacán, Metepec, Atizapán, "
    "Cuautitlán, Tultitlán, Huixquilucan, Zumpango, Tecámac, Tizayuca, Tulancingo, Real del Monte, Huasca, Ixmiquilpan, "
    "Tequisquiapan, Bernal, San Juan del Río, Dolores Hidalgo, Silao, Pénjamo, Lagos de Moreno, Tepatitlán, Ajijic, Chapala, "
    "Ciudad Guzmán, Autlán, Ameca, Ocotlán, Cajititlán, Tlajomulco, El Salto, Compostela, San Blas, Jerez, Sombrerete, "
    "Matehuala, Ciudad Valles, Xilitla, Rioverde, Tamazunchale, Ciudad Mante, Altamira, Soto la Marina, Linares, "
    "Cadereyta, Montemorelos, Sabinas, Parras, Cuatro Ciénegas, Arteaga, Ramos Arizpe",
 4: "",
 5: "",
},
"animal_montana": {
 1: "cabra=cabra montés=cabras, águila=águila real=águilas, oso=osos, lobo=lobos, marmota, rebeco=sarrio=gamuza, buitre, llama, yak, puma, "
    "cóndor, leopardo de las nieves=pantera de las nieves, alpaca, íbice",
 2: "quebrantahuesos, muflón, ciervo, corzo, jabalí, zorro, lince, armiño, comadreja, garduña, marta, tejón, liebre, "
    "liebre de montaña=liebre variable=liebre ártica, perdiz nival=lagópodo, urogallo, perdiz, chova=chova piquirroja, chova piquigualda, "
    "treparriscos, acentor alpino, buitre leonado, alimoche, halcón, búho real=búho, vicuña, guanaco, chinchilla, oso de anteojos, "
    "oso pardo, panda=panda gigante, panda rojo, cabra de las Rocosas=cabra blanca, carnero de las Rocosas=borrego cimarrón, takin, "
    "markhor, tahr, argalí, gorila de montaña=gorila, macaco japonés, tritón pirenaico=tritón, salamandra, víbora=víbora áspid, "
    "lagartija pirenaica=lagartija, mariposa apolo, lobo ibérico, desmán ibérico=desmán, ardilla, lirón, topillo nival, musaraña, "
    "bucardo=cabra pirenaica, San Bernardo, oso negro, grizzly, cuervo, "
    "águila perdicera, cóndor andino, lince boreal, glotón, pika, vizcacha, cabra alpina, "
    "ciervo almizclero, oso tibetano, mono dorado, gato montés, cernícalo, milano, azor, gavilán, "
    "carbonero, pinzón, petirrojo, mirlo, picamaderos, pito negro",
 3: "verderón serrano, gorrión alpino, colirrojo tizón, roquero rojo, bisbita, alondra, escribano, pito real, pico mediano, "
    "mochuelo boreal, lechuza, autillo, cárabo, búho chico, buitre negro, águila culebrera, águila calzada, halcón peregrino, "
    "cabra montés de Gredos, uapití=wapití, ciervo rojo, serau, goral, tur, bharal, cabra azul, "
    "pudú, huemul, taruca, gato andino, zorro andino, tapir de montaña, chinchilla de cola corta, "
    "pájaro carpintero, pinzón de montaña, gorrión nival, chorlito carambolo, perdiz pardilla, gallo lira, grévol, "
    "víbora de Seoane, culebra lisa, rana bermeja, sapo partero, tritón alpino, salamandra rabilarga",
 4: "",
 5: "",
},
"en_cumpleanos": {
 1: "tarta=tarta de cumpleaños=pastel, velas=vela, regalos=regalo, globos=globo, piñata, cumpleañero=cumpleañera, invitados=amigos, "
    "familia, fiesta, cumpleaños feliz=canción=canción de cumpleaños=happy birthday, gorros=gorritos=gorro de fiesta, chuches=golosinas, "
    "confeti, tarjeta=felicitación=tarjeta de felicitación, música, soplar las velas",
 2: "matasuegras, guirnaldas=guirnalda, serpentinas, cartel de feliz cumpleaños=cartel, sándwiches=sandwiches=sandwichitos, "
    "patatas=patatas fritas, ganchitos=gusanitos, refrescos, Coca-Cola=Coca Cola, zumo=zumos, pizza, bocadillos=bocatas, "
    "tirón de orejas=tirar de las orejas=estirar las orejas, deseo=pedir un deseo, fotos, vídeo, payaso, mago, animador=animadores, "
    "castillo hinchable, juegos, juego de la silla, gallinita ciega, pintacaras=pinta caras, bolsitas de chuches=bolsa de chuches, "
    "platos de plástico=platos, vasos de plástico=vasos, servilletas, mantel, cuchillo, champán=cava, brindis, discurso, "
    "vela con número=velas de número, edad, años, dinero=sobre con dinero=sobre, papel de regalo=envoltorio, lazo, abrazos, besos, "
    "llamadas, mensajes, WhatsApp, Instagram, felicitaciones, bengalas, karaoke, baile, DJ, cena, comida, restaurante, "
    "parque de bolas, McDonald's=Burger King, chiquipark, invitaciones=invitación, bizcocho, nata, chocolate, fondant, "
    "fiesta sorpresa=sorpresa, decoración, mesa de dulces=candy bar, palomitas, helado, magdalenas=cupcakes=muffins, donuts, "
    "vino, cerveza, chupitos, resaca, bote=regalo conjunto, vale regalo=tarjeta regalo, pinchos=pinchitos, tortilla=tortilla de patatas, "
    "empanada, croquetas, jamón, aperitivos=picoteo, Doritos, Cheetos, Lacasitos, nubes=nubes de golosina, piruletas, gominolas, "
    "corona, banda=banda de cumpleaños, tiara, photocall=fotomatón, globos de helio, globos de números, cotillón, pitos=silbatos, "
    "Las mañanitas, cumpleaños, cumple, niños, abuelos, primos, tíos, padres, Nocilla=sandwiches de Nocilla, bollos, "
    "fiesta temática, disfraces=disfraz, máscaras, caretas, collares hawaianos, gafas divertidas, pajitas, purpurina",
 3: "velas mágicas=velas que no se apagan, velas chispeantes, topper=topper de tarta, figuritas de la tarta, letras de feliz cumpleaños, "
    "número de la edad, barra libre, cubata=cubatas, tarta de la abuela, tarta de galletas, tarta de chuches, "
    "bizcocho de yogur, brownie, galletas, tarta de queso, tarta de fresa, tarta de trufa, Sacher, tarta Selva Negra, "
    "Happy birthday to you, Que los cumplas feliz, Feliz feliz en tu día, Cumpleaños feliz te deseamos a ti, "
    " recordatorio de Facebook, muro de Facebook, story de Instagram, "
    "lista de deseos, ticket regalo, bollería en la oficina, bollos para la oficina, "
    "bolsa de cotillón, piñata de cartón, palo de la piñata, ojos vendados, gymkana=gincana=yincana, "
    "búsqueda del tesoro, juego de las sillas, pasar la patata caliente, sillas musicales, carrera de sacos, "
    "pintar camisetas, manualidades, cuentacuentos, títeres=guiñol, burbujas=pompas de jabón, globoflexia, "
    "trampolín, cama elástica, bolera, láser tag, escape room, karting, cine, piscina de bolas, ludoteca",
 4: "",
 5: "",
},
})
MANO.update({
"forma_feo": {
 1: "feo=fea=feos=feas, callo=un callo, cardo=un cardo, adefesio, horrible, feísimo=feísima, espantoso=espantosa, "
    "esperpento, monstruo=un monstruo, orco=un orco, más feo que pegar a un padre=más feo que pegarle a un padre, "
    "coco=un coco, engendro, poco agraciado=poco agraciada",
 2: "feúcho=feúcha=feíto=feíta=feote=feota, horroroso=horrorosa, espantajo, birria=una birria, mamarracho=mamarracha, esperpéntico, "
    "más feo que Picio=feo como Picio=Picio, aborto, cardo borriquero, petardo=un petardo, bicho=un bicho, bicharraco, "
    "gárgola, feo con ganas, feo de cojones, feo como un demonio=feo como el demonio, más feo que el hambre, "
    "feo a rabiar, de mal ver, no muy agraciado=no muy agraciada=nada agraciado, poco favorecido=poco favorecida, desagradable, "
    "repugnante, asqueroso=asquerosa, grotesco=grotesca, deforme, contrahecho, malcarado=malencarado, "
    "cara de acelga, cara de mono=mono, troll, gremlin, Gollum, ogro, Shrek, Frankenstein, Quasimodo=Cuasimodo, Betty la fea, "
    "aborto de la naturaleza=un aborto de la naturaleza, monstruito, cara de pie=tiene cara de pie, "
    "feo como un susto, feo como el pecado=más feo que el pecado, más feo que un frigorífico por detrás, "
    "un horror=horror, un desastre, ugly, callo malayo, cara de rata, cara de sapo=sapo, escuerzo, "
    "mal parecido=malparecido=mal parecida, poco atractivo=poco atractiva, aberración, bagre, "
    "horripilante, horrendo=horrenda, monstruoso=monstruosa, bestia, cromo=un cromo, careto",
 3: "lagarto=lagarta, adefesio con patas, feo de pelotas, atroz, antiestético, desgarbado, desfavorecido, "
    "loro=un loro, cacatúa=una cacatúa, macaco, orangután, bruja=una bruja, arpía=harpía, "
    "da miedo=feo que da miedo, más feo que un dolor, más feo que un coche por debajo, "
    "más feo que Carracuca=Carracuca, feo como un sapo, feo como un tiro=más feo que un tiro, feo de narices, feo de la leche, "
    "feo que te cagas, le pegó el árbol de la fealdad=árbol de la fealdad, se cayó del árbol de la fealdad=se cayó del árbol de los feos, "
    "se dio con todas las ramas=le dio con todas las ramas, bichejo, criatura, chungo=chunga, "
    "no se lo salta un gitano=que no se lo salta un gitano, no se lo salta un torero, no tiene un pase=no tiene ni un pase, "
    "tiene buena personalidad=buena personalidad, es muy simpático, guapo por dentro, normalito=normalita, del montón, "
    "feo pero con gracia, feo pero simpático, cardo de narices, cara de susto, cara de perro, cara de pocos amigos, cara de bulldog, "
    "estantigua, mostrenco, zarrapastroso, hórrido, disforme, mal hecho=malhecho, malagestado=mal agestado, "
    "tarasca, cuco, hombre del saco, espantapájaros, monigote, bodrio, gañán, chupacabras, bulldog, "
    "más feo que el sobaco de un mono, más feo que el culo de un mono, más feo que un pie=feo como un pie, "
    "más feo que una patada en los huevos=más feo que una patada en la boca, más feo que una nevera por detrás, "
    "feo como un bicho, feo como un mono, más feo que un mono, feo como una noche sin luna, más feo que un camión de frente",
 4: "",
 5: "",
},
"tiene_timbre": {
 1: "puerta=puertas=puerta de casa, casa=casas, bici=bicicleta=bicis, teléfono=teléfonos, portero automático=portero=telefonillo=interfono, "
    "colegio=cole=escuela, autobús=bus=autobuses, despertador=reloj despertador, reloj, móvil=teléfono móvil, piso=pisos, "
    "tren, tranvía, ascensor, campana",
 2: "instituto=insti, recepción=hotel=recepción de hotel, mostrador, tienda=tiendas, portal, edificio, chalet=chalé, "
    "videoportero, alarma=alarmas=alarma de incendios, alarma antirrobo, detector de humo, "
    "microondas, horno, lavadora, secadora, lavavajillas=lavaplatos, temporizador de cocina=temporizador, reloj de cocina, "
    "campanilla=campanilla de recepción=timbre de hotel, ring de boxeo=boxeo=combate de boxeo, campana de la iglesia, "
    "concurso de la tele=concurso=pulsador de concurso=pulsador, Pasapalabra, Saber y ganar, Alta tensión, El precio justo, "
    "metro, cercanías, taxi, patinete=patinete eléctrico, triciclo, coche, moto, "
    "fábrica=sirena de fábrica, oficina, consulta=consulta del médico, hospital, cama de hospital, "
    "llamador de enfermería, habitación de hospital, residencia=residencia de ancianos, avión=botón de llamada del avión, "
    "teléfono fijo, teléfono antiguo, cabina=cabina telefónica, fax, walkie-talkie=walkie, buscapersonas=busca=pager, "
    "reloj inteligente=smartwatch, voz=la voz, instrumento=instrumentos=instrumento musical, guitarra, piano, "
    "violín, trompeta, saxofón, flauta, tambor, xilófono, cantante=cantantes, Alexa, "
    "aula=clase, recreo, universidad, panadería=pastelería, carnicería, farmacia, farmacia de guardia, banco, "
    "puerta de garaje=garaje, verja, cancela, iglesia, convento, monasterio, "
    "cocina de restaurante=cocina, restaurante, bar, Correos, ayuntamiento, "
    "fin de clase=timbre de salida, timbre de entrada, sirena, ambulancia, bomberos=camión de bomberos, policía=coche de policía, "
    "carrito de los helados=furgoneta de los helados=heladero, afilador, caja registradora, caja fuerte, juguete=juguetes, "
    "vigilabebés=intercomunicador=escucha bebés, campanilla de la puerta=campanita de la tienda, llamador=aldaba",
 3: "sello=sellos=timbre fiscal, póliza, papel timbrado=papel sellado, documento oficial, escritura, letra de cambio, "
    "timbre de voz, oboe, clarinete, fagot, trompa, tuba, trombón, violonchelo=chelo, contrabajo, arpa, órgano, acordeón, gaita, "
    "castañuelas, pandereta, batería, marimba, celesta, triángulo, carillón=carrillón, campanario, catedral, ermita, Big Ben, "
    "reloj de pared, reloj de cuco=cuco, centralita, telégrafo, radio, "
    "barco, faro, sirena de niebla, submarino, cuartel, cárcel=prisión, colegio mayor, residencia de estudiantes, internado, "
    "guardería, academia, autoescuela, teatro=campana del teatro, cine, ópera, auditorio, frontón, "
    "máquina del millón=pinball, recreativa=máquina recreativa, bingo, tragaperras, "
    "Ahora caigo, Boom, Quién quiere ser millonario, Atrapa un millón, Jeopardy, "
    "tostadora, freidora de aire=airfryer, panificadora, Thermomix=robot de cocina, olla exprés=olla express, nevera=frigorífico, "
    "portería=conserje, palacio, mansión, campanilla del servicio=campanilla del mayordomo, Downton Abbey, "
    "sillón de dentista, urgencias, vagón, coche cama, autobús urbano=botón de parada=parada solicitada, "
    "funicular, teleférico, ferry, crucero, kiosco=quiosco, ferretería, mercería, zapatería, joyería, relojería, "
    "botón del timbre=botón, Ring, mirilla digital, timbre inalámbrico, Congreso=timbre de votación, Senado, Parlamento, "
    "juez=campanilla del juez, ding-dong=ding dong, gong, carrillón de la puerta, "
    "locomotora, paso a nivel, semáforo sonoro=semáforo para ciegos, sirena antiaérea, simulacro, timbre de evacuación, "
    "furgoneta de reparto, cartero, pantalla de turnos=turno, metrónomo",
 4: "",
 5: "",
},
"cancion_adele": {
 1: "Hello, Someone Like You=Someone Like U, Rolling in the Deep=Rolling, Set Fire to the Rain=Set Fire, Skyfall, Easy on Me, Rumour Has It=Rumor Has It, Chasing Pavements, "
    "Make You Feel My Love, When We Were Young, Send My Love=Send My Love (To Your New Lover)=Send My Love to Your New Lover",
 2: "Turning Tables, Water Under the Bridge, Hometown Glory=Hometown, Love in the Dark, Remedy, Million Years Ago, All I Ask, I Drink Wine, "
    "Oh My God, Hold On, To Be Loved, Cold Shoulder, Daydreamer, Right as Rain, Melt My Heart to Stone, Best for Last, "
    "Don't You Remember=Dont You Remember, He Won't Go, Take It All, I'll Be Waiting, One and Only, Lovesong, I Miss You, "
    "Sweetest Devotion, River Lea, Cry Your Heart Out, Woman Like Me, Love Is a Game, Strangers by Nature, My Little Love, "
    "Can I Get It, Lay Me Down, Crazy for You, First Love, Tired, My Same",
 3: "All Night Parking, Hiding My Heart, Fool That I Am, Many Shades of Black, That's It I Quit I'm Moving On, "
    "If It Hadn't Been for Love, Why Do You Love Me, Can't Let Go",
 4: "",
 5: "",
},
"personaje_monstruos": {
 1: "Sulley=Sullivan=James P. Sullivan=James Sullivan=Sully, Mike=Mike Wazowski=Wazowski, Boo, Randall=Randall Boggs, "
    "Waternoose=Henry J. Waternoose=Henry Waternoose=señor Waternoose, Celia=Celia Mae, Roz, Yeti=el Abominable=Abominable Hombre de las Nieves",
 2: "Fungus=Jeff Fungus, George Sanderson=George, Needleman, Smitty, Jerry=Jerry Slugworth, agentes de la CDA=CDA, "
    "Hardscrabble=decana Hardscrabble=Abigail Hardscrabble, Squishy=Scott Squibbles, Don Carlton=Don, Art, Terri y Terry=Terri=Terry, "
    "Johnny Worthington=Johnny, Archie=Archie el cerdo, profesor Knight=Derek Knight, Sherri Squibbles=madre de Squishy, "
    "Oozma Kappa=OK, Roar Omega Roar=ROR, Chet Alexander=Chet, Frank McCay, Javier Rios, Claire Wheeler, Brock Pearson, Carrie Williams, "
    "Tylor Tuskmon=Tylor, Val Little=Val, Fritz, Duncan, Cutter, Millie, Roze, Thaddeus Bile=Bile, Ricky Plesuski, Charlie Proctor=Charlie",
 3: "Mike y Sulley",
 4: "",
 5: "",
},
"ciudad_japon": {
 1: "Tokio=Tokyo=Tokio-to, Kioto=Kyoto, Osaka, Hiroshima, Nagasaki, Yokohama, Nara, Sapporo, Kobe, Nagoya, Fukushima, Okinawa",
 2: "Fukuoka, Sendai, Kawasaki, Saitama, Chiba, Kitakyushu, Sakai, Niigata, Hamamatsu, Kumamoto, Sagamihara, Okayama, "
    "Shizuoka, Kagoshima, Hakodate, Kanazawa, Nikko, Kamakura, Hakone, Himeji, Naha, Matsuyama, Takayama, Nagano, Matsumoto, "
    "Aomori, Akita, Morioka, Yamagata, Kochi, Takamatsu, Tokushima, Toyama, Fukui, Gifu, Shirakawa-go=Shirakawa, "
    "Narita, Ise, Wakayama, Otaru, Asahikawa, Kushiro, Obihiro, Miyajima=Itsukushima, Beppu, Oita, Miyazaki, Saga, Kurashiki, "
    "Matsue, Tottori, Izumo, Utsunomiya, Mito, Maebashi, Kofu, Tsu, Otsu, Yamaguchi, Shimonoseki, Kagawa, "
    "Shinjuku, Shibuya, "
    "Fujiyoshida, Kawaguchiko, Kawagoe, Funabashi, Hachioji, Toyota, Toyohashi, Okazaki, Kurume, Uji",
 3: "Higashiosaka, Amagasaki, Nishinomiya, Fukuyama, Kure, Onomichi, Hirosaki, Hachinohe, Iwaki, Koriyama, "
    "Aizuwakamatsu, Tsuruoka, Sakata, Ishinomaki, Kesennuma, Rikuzentakata, Hanamaki, Ichinoseki, Hiraizumi, Tono, "
    "Kakunodate, Noshiro, Yokote, Joetsu, Nagaoka, Sado, Kashiwazaki, Takaoka, Himi, Wajima, Kaga, Komatsu, Tsuruga, "
    "Obama, Maizuru, Fukuchiyama, Amanohashidate, Miyazu, Kameoka, Takatsuki, Hirakata, Toyonaka, Suita, Ibaraki, Neyagawa, "
    "Yao, Kishiwada, Izumisano, Ashiya, Takarazuka, Akashi, Kakogawa, Ako, Toyooka, Kinosaki, Awaji, Sumoto, Naruto, "
    "Anan, Imabari, Uwajima, Niihama, Saijo, Ozu, Uchiko, Kotohira, Marugame, Sakaide, Shodoshima, Naoshima, Tamano, "
    "Tsuyama, Kasaoka, Bizen, Iwakuni, Hagi, Hofu, Ube, Shunan, Tokuyama, Iizuka, Dazaifu, Yanagawa, Omuta, "
    "Karatsu, Arita, Imari, Sasebo, Isahaya, Omura, Shimabara, Unzen, Goto, Tsushima, Iki, Hitoyoshi, Yatsushiro, Aso, "
    "Amakusa, Usuki, Yufu=Yufuin, Nobeoka, Miyakonojo, Nichinan, Takachiho, Kanoya, Ibusuki, Kirishima, Yakushima, Amami, "
    "Ishigaki, Miyako=Miyakojima, Nago, Urasoe, Ginowan, Itoman, Tomakomai, Muroran, Noboribetsu, "
    "Chitose, Ebetsu, Kitami, Abashiri, Wakkanai, Nemuro, Furano, Biei, Niseko, Rumoi, Machida, Fuchu, Chofu, "
    "Mitaka, Musashino, Tachikawa, Ome, Kawaguchi, Tokorozawa, Koshigaya, Kasukabe, Kumagaya, Chichibu, "
    "Matsudo, Kashiwa, Ichikawa, Urayasu, Kisarazu, Choshi, Tateyama, Kamogawa, Yokosuka, Fujisawa, Hiratsuka, Odawara, "
    "Atami, Ito, Shimoda, Numazu, Fuji, Fujinomiya, Gotemba, Mishima, Kakegawa, Iwata, Kosai, Toyokawa, Kariya, Anjo, "
    "Ichinomiya, Kasugai, Inuyama, Seto, Tokoname, Handa, Gamagori, Ogaki, Seki, Gujo, Gero, Hida=Hida-Takayama, "
    "Yokkaichi, Suzuka, Kuwana, Matsusaka, Toba, Nabari, Iga, Shingu, Tanabe, Shirahama, Koya=Koyasan, Yoshino, "
    "Kashihara, Ikoma, Hikone, Nagahama, Kusatsu, Omihachiman, Koka, Ueda, Saku, Suwa, Ina, Iida, Karuizawa, Hakuba, "
    "Fujikawaguchiko, Ashikaga, Tochigi, Oyama, Nasu, Tsukuba, Hitachi, Kasama, Takasaki, Kiryu, Ota, "
    "Kusatsu Onsen, Minakami",
 4: "",
 5: "",
},
"animal_asia": {
 1: "panda=oso panda=panda gigante, tigre=tigre de Bengala=tigre siberiano, elefante asiático=elefante=elefante indio, orangután, "
    "yak, camello=camello bactriano, dragón de Komodo, cobra=cobra real, pavo real, panda rojo, leopardo de las nieves, mono=macaco",
 2: "gibón, tarsero, tapir malayo=tapir, rinoceronte indio=rinoceronte=rinoceronte de Java=rinoceronte de Sumatra, búfalo de agua=búfalo, "
    "oso malayo, oso tibetano=oso negro asiático=oso negro, ciervo, cabra, oso bezudo, leopardo, pantera negra, leopardo nebuloso, guepardo asiático, león asiático, "
    "tigre de Sumatra, tigre de Malasia, macaco japonés=mono de las nieves, mono narigudo, mono dorado=mono de nariz chata, langur, "
    "loris=loris perezoso, pangolín, cálao, faisán, gallo bankiva=gallo, grulla de Manchuria=grulla, mandarín=pato mandarín, "
    "pitón=pitón reticulada=pitón birmana, krait, víbora de Russell, gavial, cocodrilo de agua salada=cocodrilo, "
    "rata, ciervo sika, ciervo almizclero, muntíaco, chital=ciervo axis, sambar, banteng, gaur, nilgó, antílope tibetano=chiru, "
    "takin, onagro, kiang, caballo de Przewalski, saiga, argalí, íbice siberiano, markhor, serau, goral, lobo, chacal, dhole=perro salvaje asiático, "
    "mangosta, civeta, binturong, nutria, irbis, lince, gato de Pallas=manul, gato pescador, gato leopardo, "
    "dugongo, delfín del Irrawaddy, baiji=delfín del Yangtsé, salamandra gigante china=salamandra gigante, "
    "pez koi=carpa koi=koi, pez dorado, pez betta=luchador de Siam, gusano de seda, mantis orquídea, "
    "periquito, loro, minah, águila, garza, flamenco, ganso, cisne, cuervo, gorrión, "
    "hámster=hámster ruso=hámster dorado, jerbo, ardilla voladora, conejo, liebre",
 3: "saola, kouprey, tamaraw, anoa, babirusa, cerdo barbudo, ciervo ratón=chevrotain, ciervo de Eld, ciervo del padre David, "
    "ciervo porcino, gato de Borneo, gato de cabeza plana, gato de Temminck, gato jaspeado, gato de la jungla, "
    "lirón, marta de garganta amarilla, tejón melero, tejón japonés, perro mapache=tanuki, zorro rojo, zorro de Bengala, "
    "zorro tibetano, oso de Gobi, gacela de Mongolia, gacela persa, tahr, bharal=cabra azul, urial, "
    "macaco rhesus, macaco de cola de león, macaco cangrejero, siamang, mono de hocico chato, "
    "lémur volador=colugo, musaraña arborícola=tupaya, rata topo, puercoespín, "
    "salamandra gigante japonesa, tritón cocodrilo, rana de árbol, cobra escupidora, víbora de Wagler, culebra voladora, "
    "lagarto monitor=varano, gecko=geco=gecko tokay, dragón volador, dragón de agua chino, tortuga de caparazón blando, "
    "tortuga estrellada, cálao bicorne, faisán dorado, faisán plateado, argo real, pavo real verde, tragopán, "
    "periquito de Alejandro=loro de Alejandro, martín pescador, mainate, bulbul, drongo, "
    "cocodrilo siamés, cocodrilo de las marismas, falso gavial, delfín del Ganges, marsopa sin aleta, "
    "tiburón ballena, manta raya, pez globo=fugu, pez arquero, pez payaso, "
    "escarabajo Hércules, escarabajo rinoceronte, mariposa atlas=polilla atlas, avispa gigante asiática=avispón asiático=avispa asiática, "
    "ciempiés gigante, escorpión, tarántula, araña, sanguijuela, mosquito",
 4: "",
 5: "",
},
"en_supermercado": {
 1: "comida, carro=carrito=carro de la compra, cesta=cestas, caja=cajas, cajero=cajera=cajeros, fruta=frutas, verdura=verduras, "
    "pan, leche, carne, pescado, bebidas, ofertas=oferta, bolsas=bolsa, estanterías=estantes, pasillos=pasillo, gente=clientes",
 2: "frutería, carnicería, pescadería, charcutería, panadería, congelados=arcón congelador=congeladores, neveras=nevera, "
    "lácteos, yogures=yogur, huevos, queso, jamón, embutido, fiambre, pollo, agua, refrescos, cerveza, vino, zumos=zumo, "
    "galletas, cereales, chocolate, café, té, azúcar, sal, aceite, vinagre, arroz, pasta, legumbres, conservas=latas, "
    "patatas, patatas fritas=snacks, chuches=golosinas, helados, pizzas=pizza, platos preparados, productos de limpieza=limpieza, "
    "detergente, lejía, papel higiénico, servilletas, champú, gel, pasta de dientes=dentífrico, desodorante, compresas, pañales, "
    "comida para perros=comida de mascotas, reponedor=reponedores, guardia de seguridad=seguridad=vigilante, "
    "encargado, dependiente=dependientes, carnicero, pescadero, frutero, panadero, charcutero, "
    "caja de autocobro=autocobro=autopago=cajas automáticas, cinta=cinta de la caja, datáfono, tarjeta, dinero, monedas, "
    "ticket=tique=tiquet=recibo, precios=etiquetas=etiquetas de precio, código de barras=lector de código de barras, escáner, báscula=balanza, "
    "número=turno=dispensador de números=coger número, cola=colas, carteles, folletos=catálogo, tarjeta de cliente=tarjeta de puntos, "
    "puerta automática, aparcamiento=parking, carros en fila, monedas para el carro, guantes=guantes de plástico, "
    "bolsas de fruta=bolsas de plástico, cupones=cupón, 2x1, marca blanca, Hacendado, Mercadona, Carrefour, Lidl, Dia, Alcampo, Eroski, "
    "música=hilo musical, megafonía, cámaras, alarma, chicles=chicles de la caja, pilas, revistas, flores, "
    "productos frescos, pasillo de bebés, perfumería, droguería, bazar, menaje, sección ecológica, "
    "panes de molde=pan de molde, bollería, dulces, harina, levadura, especias, salsas, kétchup=ketchup, mayonesa, mostaza, "
    "tomate frito, atún, sardinas, aceitunas, frutos secos, pipas, bombones, turrones, polvorones",
 3: "sushi=puesto de sushi, zumo de naranja natural=máquina de zumo, horno de pan=horno, pollos asados=pollo asado, "
    "sección de comida preparada=comida para llevar, cafetería, bar, zona de degustación=degustación=promotora=azafata, "
    "cava, licores, whisky, ginebra, ron, vodka, cubitos de hielo=hielo, "
    "mostrador, vitrina, expositor, cabecera de góndola=góndola, isla, palés=palets, cajas de cartón, transpaleta, toro=carretilla, "
    "almacén, muelle de carga, camión, repartidor, compra online=pedido online=pedidos, preparador de pedidos, "
    "punto de recogida, taquillas=consigna, baño=aseos, fuente de agua, desfibrilador, extintor, salida de emergencia, "
    "cesta de oferta=cesta de rebajas, productos a punto de caducar=fecha de caducidad=caducidad, descuento=pegatina de descuento, "
    "cartel de oferta, precio por kilo, precio por litro, IVA, devolución=devoluciones, hoja de reclamaciones, atención al cliente, "
    "cajero automático, máquina de reciclaje=máquina de envases=reciclaje, contenedor de pilas, papelera, "
    "recogida de alimentos=banco de alimentos, carro de bebé, carro pequeño, carrito con ruedas, carro de dos pisos, "
    "carro infantil=carro de coche para niños, sillita para bebés, mopa, fregona, limpiador, cartel de suelo mojado, "
    "lechuga, tomate, cebolla, plátano, manzana, naranja, pera, uvas, fresas, melón, sandía, piña, aguacate, "
    "ternera, cerdo, cordero, chuletas, filetes, carne picada, salchichas, hamburguesas, merluza, salmón, gambas, mejillones, "
    "pulpo, calamares, bacalao, lomo, chorizo, salchichón, mortadela, pavo, "
    "Nocilla, Nutella, ColaCao=Cola Cao, Nesquik, Coca-Cola=Coca Cola, Fanta, Aquarius, Mahou, Estrella Galicia, "
    "pañuelos, cuchillas, maquinillas, tampones, toallitas, biberones, potitos, leche de fórmula, "
    "pienso, arena para gatos, fregasuelos, suavizante, lavavajillas, estropajo, bayetas, bolsas de basura, "
    "papel de aluminio=papel albal, papel film, papel de cocina, velas, cerillas, mecheros, bombillas, "
    "tuppers, Aldi, Consum, Ahorramas, BM, Gadis, Froiz, Hipercor, El Corte Inglés, Supercor, Caprabo, Bonpreu, Condis, "
    "Covirán=Coviran, Spar, Simply, Masymas, Family Cash, Lupa, Alimerka, Carrefour Express, "
    "listas de la compra=lista de la compra, señora mayor, niños, abuelos, colado=colarse, gente que se cuela",
 4: "",
 5: "",
},
})

MANO.update({
"forma_amigo": {
 1: "amigo=amiga=amigos=amigas, colega=colegas, compañero=compañera=compañeros, tío=tía, tronco=tronca, socio=socia, "
    "compi=compis, colegui=coleguis, hermano=hermana=hermanos, bro=brother=brothers, mejor amigo=mejor amiga=bff, "
    "compadre=compadres, pana=panas, amiguete=amiguetes=amiguito=amiguita",
 2: "compinche=compinches, camarada=camaradas, cuate=cuates, parcero=parce=parcera, carnal=carnala, broder=bróder=brou, "
    "hermanito=hermanita, sis=sister, besti=bestie=besty=bestis, amigui=amiguis, alma gemela, uña y carne=uña y mugre, "
    "inseparable=inseparables, confidente, aliado=aliada, allegado=allegada, compa=compas, comadre, "
    "compañero de piso=compi de piso, compañero de clase=compi de clase, compañero de trabajo=compi de trabajo, "
    "amigo del alma=amiga del alma, amigo íntimo=amiga íntima=íntimo=íntima, amigo de toda la vida=amiga de toda la vida, "
    "amigo de la infancia=amiga de la infancia, amigo de verdad=amigo verdadero, amigo de confianza, "
    "coleguita=coleguilla=colegueta, tronqui=tronquete, primo=prima, tete=tet, nano=nana, macho, nen=nena, chamo=chama, "
    "cómplice, partner, amigote=amigotes, amigacho=amigachos",
 3: "pata, causa, mae, asere, ñaño=ñaña, llave, compay, valedor, manín=manina, manito=mano, "
    "follamigo=follamiga=amigo con derecho a roce=amigo con derechos=amigovio=amigovia, amigo invisible, amigo imaginario, "
    "amigo por correspondencia, escudero=fiel escudero, compañero de fatigas, compañero de batallas, compañero de viaje, "
    "compañero de armas=hermano de armas, compañero de pupitre, compañero de juergas=compañero de farra, compañero de equipo, "
    "hermano de otra madre, hermano de sangre, friend=friends, buddy, pal, mate, ami, amico, amic, lagun, "
    "gomía, cumpa, yunta, adlátere, conmilitón, cofrade, correligionario, contertulio, conocido=conocida",
 4: "amigazo=amigaza, amiguísimo=amiguísima, carnalito, compañerito=compañerita, consocio, colleguita, "
    "amigo del colegio, amigo del barrio, amigo del pueblo, amigo de clase, amigo de fiesta, amigo de Instagram, "
    "amigo de Facebook, amigo virtual, amigo online, best friend, buddy buddy, homie, dude, bro de mi vida, "
    "pibe, compadrito, colega del alma",
 5: "fratello, Freund, amigo entrañable, acompañante, camarada de armas, colega de profesión, colega de trabajo, "
    "socio de negocios, compañero de aventuras, compañero de vida, amigo fiel, amigo leal",
},
"tiene_ventanas": {
 1: "casa=casas, coche=coches, edificio=edificios, avión=aviones, tren=trenes, autobús=autobuses=bus, piso=pisos, "
    "habitación=habitaciones=cuarto, oficina=oficinas, colegio=escuela, tienda=tiendas, barco=barcos, rascacielos, "
    "iglesia, castillo, Windows=sistema operativo Windows=ordenador=ordenadores",
 2: "hospital, catedral, furgoneta, camión, caravana=autocaravana=camper, tranvía, metro, taxi, ambulancia, "
    "coche de policía, helicóptero, avioneta, cabaña, chalet=chalé, ático, buhardilla, cocina, salón, dormitorio, "
    "baño=cuarto de baño, aula=clase, biblioteca, museo, hotel, palacio, ayuntamiento, estación, aeropuerto, "
    "centro comercial, cafetería, restaurante, bar, banco, comisaría, nave espacial, cohete, tractor, grúa, "
    "cabina de teléfono, ascensor, teleférico, telecabina, noria, casa de muñecas, casita del árbol=casa del árbol, "
    "caseta, quiosco=kiosco, invernadero, tienda de campaña, yate, crucero, ferry, velero, cárcel=prisión, convento, "
    "monasterio, mezquita, sinagoga, templo, fábrica, granja, rulot=roulotte, casa rural, masía, cortijo, bloque de pisos, "
    "torre, faro, teatro, estadio, sobre=sobres, escaparate=escaparates, microondas, horno, lavadora, autocar, limusina, "
    "todoterreno, monovolumen, furgo, AVE, cercanías, tren de alta velocidad, submarino",
 3: "ojo de buey, claraboya=tragaluz, buque, portaaviones, trasatlántico, camarote, carroza=carruaje=diligencia, "
    "góndola, funicular, tren cremallera, minibús, dirigible=zepelín, estación espacial=ISS=Estación Espacial Internacional, "
    "cápsula espacial, transbordador espacial, módulo lunar, torre de control, garita, atalaya, campanario, mansarda, "
    "desván, cobertizo, caseta de obra, barracón, chabola, ermita, capilla, basílica, mezquita, pastelería, panadería, "
    "farmacia, peluquería, gimnasio, guardería, instituto, universidad, facultad, hangar, nave industrial, taller, "
    "secadora, calendario de adviento, sobre de ventanilla, taquilla=ventanilla, cabina de peaje=peaje, food truck, "
    "camión de bomberos, coche de bomberos, autobús escolar, autobús de dos pisos, tren de vapor, locomotora, vagón, "
    "cabina del camión=cabina, puente de mando, dúplex, loft, estudio, apartamento, adosado, casa de campo, refugio, "
    "albergue, hostal, pensión, motel, mansión, villa, pazo, caserío, alquería, barraca, "
    "navegador=ventanas del navegador, programa de ordenador",
 4: "casa de Barbie, casita de juguete, maqueta, casa de Lego=Lego, caja de muñeca, caja de pasta=caja de espaguetis, "
    "caja de galletas, carroza de Cenicienta, coche de juguete, nave nodriza, Halcón Milenario, "
    "minarete, colegiata, alcázar, fortaleza, torreón, molino, molino de viento, granero, establo, cuadra, palomar, "
    "observatorio, planetario, laboratorio, quirófano, sala de interrogatorios, "
    "puerta=puertas, portal, vestíbulo, galería, invernadero, mirador, balcón, terraza acristalada, porche acristalado, "
    "vidriera, rosetón, tren de juguete, autobús turístico, barco de pasajeros, catamarán, hidroavión, jet privado, "
    "camión cisterna, hormigonera, excavadora, cosechadora, carretilla elevadora, tanque, batiscafo",
 5: "nariz=ventanas de la nariz=ventanas nasales, oído=oído interno=ventana oval=ventana redonda, "
    "programa=apps, Excel, Word, sobre de carta, factura, carta del banco, funda de móvil con ventana, "
    "caja de juguete, envase, embalaje, horno de pan, horno microondas, estufa de leña=chimenea con cristal, "
    "puerta de horno, puerta del microondas, "
    "casa encantada, Casa Blanca, Empire State, Burj Khalifa, Sagrada Familia, El Escorial, Alhambra, "
    "Rapunzel=torre de Rapunzel, castillo de Disney, Hogwarts, Titanic, Orient Express, Hogwarts Express",
},
})

MANO.update({
"cancion_alboran": {
 1: "Solamente tú=Solamente tu, Perdóname=Perdoname, Miedo, Te he echado de menos, Por fin, Saturno, Prometo, Tanto, "
    "La llave, No vaya a ser, Pasos de cero, Recuérdame=Recuerdame",
 2: "Quién=Quien, El beso, Éxtasis=Extasis, Dónde está el amor=Donde esta el amor, Vívela=Vivela, Caramelo, "
    "Desencuentro, Deja de volverme loca, Tu refugio, Vuelvo a verte, Está permitido=Esta permitido, "
    "Quimera, La escalera, Boca de hule, Si hubieras querido, Tabú=Tabu, La cuarta hoja=La cu4rta hoja",
 3: "Perdóname con Carminho=Perdoname con Carminho, "
    "Dónde está el amor con Jesse y Joy, Vuelvo a verte con Malú=Vuelvo a verte con Malu, "
    "Tabú con Ava Max=Tabu con Ava Max, La cuarta hoja con Aitana y Sebastián Yatra",
 4: "",
 5: "",
},
"personaje_looney": {
 1: "Bugs Bunny=Bugs=Bugs Bunny el conejo=el conejo de la suerte, Pato Lucas=Lucas=Daffy Duck=Daffy, "
    "Porky=Porky Pig=el cerdito Porky=cerdito Porky, Piolín=Piolin=Tweety, Silvestre=Sylvester=el gato Silvestre=gato Silvestre, "
    "Correcaminos=Road Runner=el correcaminos, Coyote=Wile E. Coyote=el coyote=Wile E Coyote, "
    "Taz=Demonio de Tasmania=Taz el demonio de Tasmania=Tasmanian Devil, Speedy González=Speedy Gonzalez=Speedy, "
    "Lola Bunny=Lola, Pepe Le Pew=Pepe le Pew=Pepe Le Piu=la mofeta, Elmer Gruñón=Elmer Grunon=Elmer=Elmer Fudd",
 2: "Sam Bigotes=Yosemite Sam=Sam, Gallo Claudio=Claudio=Foghorn Leghorn, Marvin el Marciano=Marvin=Marvin the Martian=el marciano, "
    "Abuelita=Granny=la abuelita, Héctor=Hector=Hector el bulldog=el bulldog, Gossamer=el monstruo peludo, "
    "Michigan J. Frog=la rana Michigan=rana Michigan=la rana cantante, Henery Hawk=el halcón Henery=Henery, "
    "Ralph Wolf=Ralph el lobo=el lobo Ralph, Sam Sheepdog=Sam el perro pastor=el perro pastor, "
    "Penélope=Penelope=Penelope Pussycat=la gata Penélope, Cecil=Cecil la tortuga=la tortuga Cecil, "
    "Charlie Dog=Charlie el perro, Pete Puma=Pete el puma, Barnyard Dawg=el perro del corral, "
    "Hippety Hopper=el canguro, Slowpoke Rodríguez=Slowpoke Rodriguez=Lento Rodríguez, "
    "Bruja Hazel=Witch Hazel=Hazel=la bruja Hazel, Beaky Buzzard=el buitre, K-9=K9=el perro de Marvin, "
    "Duck Dodgers=Dodgers, Petunia Pig=Petunia, Taz chica=She-Devil=Tasmanian She-Devil, "
    "Buster Bunny=Buster, Babs Bunny=Babs, Plucky Duck=Plucky, Hamton, Elmyra, Montana Max, Dizzy Devil, Furrball, "
    "Gogo Dodo, Fifi La Fume, Monstars, Swackhammer=Mister Swackhammer, Michael Jordan, LeBron James",
 3: "Bosko, Buddy, Beans, Inki, Sniffles, Claude Cat=el gato Claude, Hubie y Bertie=Hubie=Bertie, Marc Antony, Pussyfoot, "
    "Cool Cat, Merlin the Magic Mouse, Bunny y Claude, Blacque Jacque Shellacque, Nasty Canasta, Rocky y Mugsy=Rocky=Mugsy, "
    "Willoughby, The Crusher, Toro el toro, Egghead, Gabby Goat, Ham y Ex, Piggy, Conrad the Cat, Minah Bird, "
    "Instant Martians=los marcianos instantáneos, Count Bloodcount=conde Bloodcount, Mac y Tosh=los topos Mac y Tosh, "
    "los Goofy Gophers, Sweetie, Shirley the Loon, Calamity Coyote, Little Beeper, Fowlmouth, Concord Condor, "
    "Tina Russo, Ace Bunny, Lexi Bunny, Danger Duck, Rev Runner, Tech E. Coyote, Slam Tasmanian, Loonatics, "
    "Baby Bugs, Baby Lucas=Baby Daffy, Baby Taz, Baby Piolín=Baby Tweety, Baby Silvestre=Baby Sylvester, Baby Lola, "
    "Silvestre Junior=Sylvester Junior",
 4: "",
 5: "",
},
})

MANO.update({
"ciudad_brasil": {
 1: "São Paulo=Sao Paulo=San Pablo=San Paulo, Río de Janeiro=Rio de Janeiro=Río=Rio, Brasilia=Brasília, "
    "Salvador=Salvador de Bahía=Salvador de Bahia=Bahía=Bahia, Fortaleza, Recife, Manaos=Manaus, Belo Horizonte, "
    "Curitiba, Porto Alegre=Puerto Alegre, Florianópolis=Florianopolis",
 2: "Belém=Belem=Belén do Pará=Belém do Pará, Natal, Foz do Iguaçu=Foz do Iguacu=Foz de Iguazú=Foz de Iguazu=Iguazú=Iguazu=Iguaçu, Santos, "
    "Campinas, Goiânia=Goiania, São Luís=Sao Luis=San Luis de Marañón, Maceió=Maceio, João Pessoa=Joao Pessoa, "
    "Teresina, Aracaju, Vitória=Vitoria, Cuiabá=Cuiaba, Campo Grande, Porto Velho, Macapá=Macapa, Boa Vista, Palmas, "
    "Rio Branco, Niterói=Niteroi, Guarulhos, Petrópolis=Petropolis, Paraty=Parati, Búzios=Buzios=Armação dos Búzios, "
    "Ouro Preto, Olinda, Porto Seguro, Ilhéus=Ilheus, Juiz de Fora, Ribeirão Preto=Ribeirao Preto, Uberlândia=Uberlandia, "
    "Sorocaba, Joinville, Blumenau, Londrina, Maringá=Maringa, Pelotas, Caxias do Sul, Santo André=Santo Andre, "
    "São Bernardo do Campo=Sao Bernardo do Campo, Osasco, Duque de Caxias, Nova Iguaçu=Nova Iguacu, "
    "São Gonçalo=Sao Goncalo, Feira de Santana, Campina Grande, Jericoacoara, Gramado, Angra dos Reis, "
    "Fernando de Noronha, São José dos Campos=Sao Jose dos Campos, Jundiaí=Jundiai, Cabo Frio, Arraial do Cabo, "
    "Balneário Camboriú=Balneario Camboriu=Camboriú, Ubatuba, Guarujá=Guaruja, Ilhabela, Bonito, Manaus",
 3: "Petrolina, Juazeiro, Mossoró=Mossoro, Santarém=Santarem, Bauru, Piracicaba, Taubaté=Taubate, Volta Redonda, "
    "Campos dos Goytacazes, Itajaí=Itajai, Chapecó=Chapeco, Cascavel, Ponta Grossa, Santa Maria, Canoas, Novo Hamburgo, "
    "Anápolis=Anapolis, Montes Claros, Ipatinga, Governador Valadares, Uberaba, Divinópolis=Divinopolis, Sete Lagoas, "
    "Diamantina, Tiradentes, Mariana, Congonhas, Lençóis=Lencois, Corumbá=Corumba, Dourados, Rondonópolis=Rondonopolis, "
    "Sinop, Ji-Paraná=Ji-Parana, Imperatriz, Caruaru, Garanhuns, Arapiraca, Vitória da Conquista=Vitoria da Conquista, "
    "Itabuna, Camaçari=Camacari, Lauro de Freitas, Parintins, Tabatinga, Marabá=Maraba, Altamira, Parauapebas, Ananindeua, "
    "Vila Velha, Serra, Cariacica, Guarapari, São Vicente=Sao Vicente, Praia Grande, Bertioga, Campos do Jordão=Campos do Jordao, "
    "Aparecida, Holambra, Franca, São Carlos=Sao Carlos, Araraquara, Presidente Prudente, Marília=Marilia, Limeira, "
    "Americana, Barueri, Diadema, Mauá=Maua, Carapicuíba=Carapicuiba, Mogi das Cruzes, Itaquaquecetuba, Taboão da Serra, "
    "Suzano, Belford Roxo, São João de Meriti=Sao Joao de Meriti, Nova Friburgo, Teresópolis=Teresopolis, Macaé=Macae, "
    "Resende, Barra Mansa, Itaboraí=Itaborai, Juazeiro do Norte, Sobral, Crato, Caucaia, Maracanaú=Maracanau, "
    "Parnaíba=Parnaiba, Bagé=Bage, Uruguaiana, Rio Grande, Passo Fundo, Gravataí=Gravatai, Viamão=Viamao, "
    "Jaboatão dos Guararapes=Jaboatao dos Guararapes, Contagem, Betim, Porto de Galinhas, Maragogi, Pipa, Itacaré=Itacare, "
    "Morro de São Paulo, Trancoso, Canoa Quebrada, Arraial d'Ajuda, Ilha Grande, Bombinhas, Garopaba, Torres, "
    "Canela, Bento Gonçalves=Bento Goncalves, Pirenópolis=Pirenopolis, Alto Paraíso de Goiás, Chapada dos Guimarães, "
    "Barreirinhas, São Sebastião=Sao Sebastiao, Paranaguá=Paranagua, Foz, Guaíra=Guaira",
 4: "Cachoeiro de Itapemirim, Linhares, Colatina, Teixeira de Freitas, Eunápolis=Eunapolis, Jequié=Jequie, Alagoinhas, "
    "Barreiras, Luís Eduardo Magalhães, Paulo Afonso, Juazeiro da Bahia, Santo Antônio de Jesus, Valença, Cruz das Almas, "
    "Vitória de Santo Antão, Cabo de Santo Agostinho, Paulista, Igarassu, Goiana, Serra Talhada, Arcoverde, "
    "Patos, Sousa, Cajazeiras, Bayeux, Santa Rita, Parnamirim, Caicó=Caico, Açu, Iguatu, Quixadá=Quixada, Crateús, "
    "Picos, Floriano, Timon, Caxias, Codó, Bacabal, Açailândia, Balsas, São José de Ribamar, Castanhal, Abaetetuba, "
    "Cametá, Bragança, Itaituba, Redenção, Tucuruí, Itacoatiara, Manacapuru, Tefé, Coari, Humaitá, Cruzeiro do Sul, "
    "Araguaína=Araguaina, Gurupi, Porto Nacional, Rio Verde, Jataí, Catalão, Itumbiara, Luziânia, Águas Lindas de Goiás, "
    "Aparecida de Goiânia, Valparaíso de Goiás, Formosa, Caldas Novas, Três Lagoas, Ponta Porã, Naviraí, Várzea Grande, "
    "Cáceres, Barra do Garças, Tangará da Serra, Lucas do Rio Verde, Sorriso, Vilhena, Ariquemes, Cacoal, "
    "Poços de Caldas, Pouso Alegre, Varginha, Lavras, Barbacena, São João del-Rei=Sao Joao del Rei, Conselheiro Lafaiete, "
    "Itabira, Teófilo Otoni, Patos de Minas, Araxá=Araxa, Passos, Muriaé, Ubá, Viçosa, Itajubá, Poá, Cotia, Itapevi, "
    "Embu das Artes, Hortolândia, Sumaré, Indaiatuba, Itu, Salto, Atibaia, Bragança Paulista, Jacareí, Pindamonhangaba, "
    "Guaratinguetá, Lorena, Caraguatatuba, São José do Rio Preto, Araçatuba, Birigui, Botucatu, Ourinhos, Assis, "
    "Itapetininga, Registro, Rio Claro, São Caetano do Sul, Ribeirão Pires, Santana de Parnaíba, Angra, Paracambi, "
    "Queimados, Nilópolis, Mesquita, Magé, Maricá, Saquarema, Araruama, Rio das Ostras, Itaperuna, Três Rios, "
    "Foz do Iguaçu, Toledo, Guarapuava, Apucarana, Arapongas, Umuarama, Paranavaí, Campo Mourão, Francisco Beltrão, "
    "Pato Branco, São José dos Pinhais, Colombo, Araucária, Lages, Criciúma=Criciuma, Tubarão, Palhoça, São José, "
    "Brusque, Jaraguá do Sul, Rio do Sul, Concórdia, Joaçaba, Erechim, Santa Cruz do Sul, Lajeado, Santo Ângelo, "
    "Santana do Livramento, Alegrete, Cachoeira do Sul, São Leopoldo, Sapucaia do Sul, Esteio, Alvorada, Cachoeirinha",
 5: "Ouro Branco, Sabará, Caeté, Nova Lima, Santa Luzia, Ribeirão das Neves, Vespasiano, Lagoa Santa, Brumadinho, "
    "São Lourenço, Caxambu, Monte Verde, Penedo, Visconde de Mauá, Vassouras, Valença do Rio, Conservatória, "
    "Cunha, São Luiz do Paraitinga, Paraibuna, Iguape, Cananéia, Ilha Comprida, Peruíbe, Itanhaém, Mongaguá, "
    "Brotas, São Pedro, Águas de Lindóia, Serra Negra, Socorro, Amparo, Pedreira, Embu, Mairiporã, Nazaré Paulista, "
    "Penha, Navegantes, Porto Belo, Imbituba, Laguna, Urubici, São Joaquim, Nova Petrópolis, Cambará do Sul, "
    "São Miguel das Missões, Chuí, Jaguarão, Antonina, Morretes, Guaratuba, Matinhos, Pontal do Paraná, Ilha do Mel, "
    "Tibau do Sul, São Miguel do Gostoso, Galinhos, Touros, Cumbuco, Aquiraz, Beberibe, Camocim, Jijoca de Jericoacoara, "
    "Tutóia, Santo Amaro do Maranhão, Alcântara, Salinópolis, Soure, Alter do Chão, Novo Airão, Presidente Figueiredo, "
    "Barcelos, São Gabriel da Cachoeira, Oiapoque, Pacaraima, Xapuri, Brasileia, Guajará-Mirim, Chapada Diamantina, "
    "Mucugê, Igatu, Caravelas, Prado, Cumuruxatiba, Santa Cruz Cabrália, Canavieiras, Una, Barra Grande, Maraú, "
    "Itacimirim, Praia do Forte, Mata de São João, Cachoeira, São Félix, Penedo de Alagoas, Piranhas, São Miguel dos Milagres, "
    "Japaratinga, Barra de São Miguel, Marechal Deodoro, Tamandaré, Sirinhaém, Ipojuca, Itamaracá, Conde, Pitimbu, "
    "Cabedelo, Baía Formosa, Areia Branca, Natividade, Mateiros, Pirenópolis, Cidade de Goiás=Goiás, São Jorge, "
    "Nobres, Poconé, Bonito de Mato Grosso, Miranda, Aquidauana, Jardim, Ladário",
},
"animal_bajo_tierra": {
 1: "topo=topos, lombriz=lombrices=gusano=gusanos, conejo=conejos, hormiga=hormigas, ratón=raton=ratones, rata=ratas, "
    "suricata=suricato=suricatas=suricatos, marmota=marmotas, tejón=tejon=tejones, zorro=zorros, serpiente=serpientes, "
    "escarabajo=escarabajos, termita=termitas",
 2: "lombriz de tierra=gusano de tierra, tarántula=tarantula, ardilla terrestre=ardilla de tierra=ardilla listada=chipmunk=ardilla=ardillas, "
    "perrito de las praderas=perritos de las praderas, armadillo, ornitorrinco, wombat=uombat, "
    "tortuga del desierto=tortuga gopher=tortuga=tortugas, cigarra=cigarras=chicharra, grillotopo=grillo topo=alacrán cebollero, grillo, "
    "larva=larvas, cochinilla=bicho bola, ciempiés=ciempies, milpiés=milpies, escorpión=escorpion=alacrán=alacran, "
    "hámster=hamster, jerbo=jerbos, topillo=topillos=ratón de campo, rata topo=rata topo desnuda=rata lampiña, "
    "tuza=gopher, musaraña=musarana, fénec=fenec=feneco=zorro del desierto, mangosta, tejón de la miel=ratel, "
    "pangolín=pangolin, cerdo hormiguero=oricteropo, chinchilla, vizcacha, escarabajo pelotero=escarabajo estercolero, "
    "araña=arañas, oso=osos, sapo=sapos, rana=ranas, avispa=avispas, abejorro=abejorros, cangrejo=cangrejos, "
    "salamandra, puercoespín=puercoespin, conejo de campo, conejo salvaje, hiena=hienas, lobo=lobos",
 3: "lechuza de madriguera=mochuelo de madriguera=búho de madriguera, frailecillo=frailecillos, "
    "pingüino de Magallanes=pinguino de Magallanes, abejaruco, martín pescador=martin pescador, avión zapador, "
    "cecilia=cecilias, anfisbena=culebrilla ciega, gusano blanco=gallina ciega, nematodo=nematodos, "
    "hormiga león, almeja=almejas, navaja=navajas, berberecho=berberechos, pez pulmonado, degú=degu, tuco-tuco=tucotuco, "
    "bilby=bilbi, dragón de Komodo, cocodrilo, cangrejo violinista, lagartija, eslizón, culebra, boa de arena, "
    "víbora cornuda=víbora del desierto, sapo de espuelas, sapo excavador, rana excavadora, cigarra periódica, "
    "hormiga cortadora=hormigas cortadoras de hojas, hormiga roja, hormiga de fuego, abeja minera=abejas solitarias, "
    "avispa excavadora, escarabajo rinoceronte, larva de escarabajo, oruga, crisálida=pupa, "
    "conejo europeo, ardilla de Belding, ardilla terrestre de California, marmota alpina, hurón de patas negras, "
    "zorro ártico, zorro rojo, coyote, castor, rata canguro, ratón espinoso, ratón de abazones, "
    "topo dorado, topo de nariz estrellada, puerco espín, equidna, rata almizclera, "
    "tarántula de Chile, araña lobo, araña de trampilla=araña trampera, solífugo=araña camello, "
    "escolopendra, colémbolo=colémbolos, cochinilla de humedad, tijereta, gusano de arena=gusano de la arena",
 4: "pingüino africano, petrel, pardela, paíño, golondrina de ribera=avión zapador, "
    "tortuga mora, galápago, lagarto ocelado, "
    "monstruo de Gila, eslizón tridáctilo, "
    "anguila, anguila de arena=lanzón, poliqueto=gusano marino, "
    "gusano tubícola, gusano cacahuete, sipuncúlido, lombriz marina, cangrejo de río, "
    "cangrejo fantasma, cangrejo de tierra, grillo de campo, "
    "escarabajo tigre, gusano de alambre, gusano gris, "
    "tipula=larva de típula, hormiga melífera, hormiga legionaria, termita reina, avispa de tierra, "
    "abeja de tierra",
 5: "",
},
"en_garaje": {
 1: "coche=coches, moto=motos, bici=bicicleta=bicis=bicicletas, herramientas=herramienta, cajas=caja, "
    "plaza de aparcamiento=plaza=plazas=plaza de garaje, puerta=portón=porton=puerta del garaje, rampa, "
    "columna=columnas, mando=mando del garaje, aceite, trastos=trasto, estanterías=estanteria=estante, "
    "neumáticos=neumaticos=ruedas=rueda, luz=luces=fluorescentes=fluorescente, furgoneta",
 2: "patinete=patinetes, rueda de repuesto, gato, llave inglesa, destornillador, martillo, taladro, "
    "banco de trabajo, caja de herramientas, gasolina, bidón=bidon, garrafa, manguera, cortacésped=cortacesped, "
    "escalera, cubo, aspiradora, extintor, salida de emergencia, ascensor, trastero, barrera, número de plaza, "
    "plaza de minusválidos, líneas=rayas=línea, señales, espejo=espejo convexo, cámara=cámaras, cadena, candado, "
    "bombilla, polvo, telarañas, arañas, ratones, humedad, mancha de aceite=manchas=manchas de aceite, olor a gasolina, "
    "bicis colgadas, gancho=ganchos, tabla de surf, esquís=esquis, tienda de campaña, nevera portátil, "
    "árbol de Navidad=adornos de Navidad, maleta=maletas, carrito de bebé=cochecito=carrito=carrito de la compra, sillas plegables, mesa plegable, "
    "pintura=botes de pintura, brocha, rodillo, sierra, serrucho, alicates, tornillos, clavos, cinta americana, "
    "compresor, cargador de coche eléctrico=punto de carga=cargador=cargador eléctrico, coche eléctrico=coches eléctricos, enchufe, cuadro eléctrico, contador, "
    "congelador=arcón congelador=arcón, nevera, funda del coche=lona, bomba de aire=inflador, cadenas para nieve=cadenas, "
    "triángulos, chaleco reflectante=chaleco, cajas de mudanza, baliza V16=baliza, líquido de frenos, anticongelante, taller, mecánico, "
    "elevador, foso, máquina de pago=cajero=ticket, vigilante, cabina, extractor, cubos de basura=contenedores, "
    "carretilla, pala, rastrillo, tablones=maderas, remolque, caravana, skate=monopatín, patines, balón=pelotas, "
    "juguetes, bombona de butano=bombona, trapos, guantes, coche viejo, vecinos=vecino,",
 3: "local de ensayo=grupo de música=banda, batería, mesa de ping pong=ping pong, futbolín, billar, gimnasio=pesas, "
    "rociadores=sprinklers, detector de humo, aparcacoches, desbrozadora, motosierra, sopladora, sacos de cemento=cemento, "
    "ladrillos, palés=palets, kayak=piragua, barca, quad, canasta, piscina hinchable, barbacoa, sombrilla, tumbonas, "
    "colchoneta, esponja, cera, pulidora, mono de trabajo=mono, botas, botellero=vino, latas, garrafas de agua, "
    "lijadora, sierra de calar, radial, soldador, tornillo de banco, nivel, metro, sargentos, llaves Allen, "
    "juego de llaves, llave de vaso, gato hidráulico, borriquetas, caballete, aceitera, embudo, aceite de motor, "
    "líquido limpiaparabrisas, escobillas, batería del coche, pinzas de batería, coche clásico, coche de época, "
    "moto antigua, ciclomotor, Vespa, bici estática, cinta de correr, saco de boxeo, leña, carbón, abono, "
    "macetas, tierra, semillas, herramientas de jardín, tijeras de podar, azada, regadera, aspersor, "
    "puerta automática, puerta basculante, puerta seccional, sensor de movimiento, ventilador, radiador, "
    "termo, calderas=caldera, lavadora, secadora, tendedero, ropa vieja, colchón viejo, muebles viejos, "
    "sofá viejo, cuna vieja, televisor viejo, libros viejos, revistas, periódicos, fotos antiguas, discos, cintas de vídeo, "
    "maqueta, tren eléctrico, scalextric, trineo, sacos de dormir, mochilas, cañas de pescar, bolsa de golf, "
    "raquetas, red de tenis, porterías, conos, colchón inflable, bomba de agua, generador, motocultor, "
    "cortasetos, hidrolimpiadora=Kärcher=karcher, aspirador de coche, cera para coche, ambientador, "
    "cartel de prohibido fumar, cartel de salida, flechas, espejo de esquina, topes=tope, badén, "
    "pasillo, vado, tarjeta de acceso, llavero, interfono=telefonillo, conserje, garajista, cobrador",
 4: "",
 5: "",
},
})

MANO.update({
"forma_cara": {
 1: "cara=caras=carita, jeta=jetas=geta, careto=caretos, rostro=rostros, morro=morros, faz",
 2: "semblante, fisonomía=fisionomía, facciones, rasgos=rasgos faciales, cutis, tez, hocico, fachada, "
    "jeró=jero, pinta, facha, expresión, carota",
 3: "caripela, gesto, aspecto, perfil, face, visage, faccia, rosto, catadura, haz",
 4: "visaje, efigie, facies, continente, Gesicht",
 5: "",
},
"tiene_marco": {
 1: "puerta=puertas, ventana=ventanas, cuadro=cuadros=pintura, foto=fotos=fotografía=portarretratos=portafotos=marco de fotos=cuadro de fotos, "
    "espejo=espejos, gafas=gafas de sol, diploma=título=título universitario, pizarra",
 2: "portería=porterías=marco de la portería, lámina=póster=poster, lienzo, orla, certificado, ventanal, "
    "claraboya=tragaluz=velux, mampara=mampara de ducha, escaparate, televisión=tele=televisor, pantalla=monitor, "
    "tablet=tableta, móvil=teléfono móvil, portátil=ordenador portátil, vitrina, puerta corredera, contraventana, "
    "mosquitera=mosquitero, vidriera=vitral, ventanilla, armario, puerta de cristal, puerta de entrada=puerta de casa, "
    "puerta del garaje, portón, espejo retrovisor=retrovisor, corcho=tablón de corcho, chimenea",
 3: "raqueta=raqueta de tenis, colmena=panal, bastidor=bastidor de bordar, telar, ábaco, diapositiva, panel solar=placa solar, "
    "biombo, trampilla, ojo de buey, viñeta, puerta de armario, pizarra digital, retablo, placa conmemorativa, "
    "puzle enmarcado=puzzle, mapa enmarcado, espejo de cuerpo entero, ventana de PVC, ventana de aluminio, "
    "Gioconda=Mona Lisa, cuadro de museo, gafas graduadas, ventana del avión, buhardilla, "
    "pantalla de cine, criba=tamiz=cedazo",
 4: "piano, mosquitera de puerta, cuadro eléctrico, foto de boda, orla de graduación, "
    "álbum de fotos, marco digital=marco de fotos digital, espejo del baño",
 5: "",
},
"cancion_villancico": {
 1: "Campana sobre campana=Campanas de Belén, Los peces en el río=Pero mira cómo beben=Peces en el río=Brincan y bailan, "
    "Noche de paz=Stille Nacht=Silent Night, Jingle Bells=Navidad Navidad=Navidad Navidad hoy es Navidad=Cascabel=Cascabeles, "
    "El tamborilero=El niño del tambor=The Little Drummer Boy=Little Drummer Boy=Ropopompom, "
    "Mi burrito sabanero=El burrito sabanero=Burrito sabanero=El burrito de Belén, "
    "Hacia Belén va una burra=Hacia Belén=Hacia Belén va una burra rin rin=Rin rin, Feliz Navidad=Feliz Navidad próspero año y felicidad, "
    "Ya vienen los Reyes Magos=Ya vienen los Reyes, Arre borriquito=Arre borriquito vamos a Belén, "
    "Blanca Navidad=White Christmas, All I Want for Christmas Is You=All I Want for Christmas, Last Christmas, "
    "La Marimorena=Ande ande ande=Ande ande ande la Marimorena, Los pastores a Belén=A Belén pastores=Los pastores",
 2: "Riu riu chiu=Riu chiu, Adeste fideles=Adeste fidelis=Venid fieles todos=Oh venid fieles=O Come All Ye Faithful, Fum fum fum, "
    "La Virgen se está peinando=Los peces, Dime niño de quién eres, Pastores venid, Los campanilleros, Gatatumba, "
    "Zumba zumba, Vamos pastores vamos, El chiquirritín=Ay del chiquirritín, Esta noche es Nochebuena, "
    "Una pandereta suena, En el portal de Belén, Un pastor comiendo sopas, La Nochebuena se viene, "
    "Madre en la puerta hay un niño, La Virgen lava pañales, Alegría alegría alegría, A la nanita nana, "
    "Jingle Bell Rock, Let It Snow, Santa Claus Is Coming to Town=Santa Claus llegó a la ciudad, "
    "Rudolph the Red-Nosed Reindeer=Rodolfo el reno=Rudolph el reno=Rudolph, Joy to the World, "
    "Oh Holy Night=O Holy Night=Oh noche santa, We Wish You a Merry Christmas=Os deseamos feliz Navidad=Te deseamos feliz Navidad, "
    "Ven a mi casa esta Navidad, Gloria in excelsis Deo=Gloria, Rockin' Around the Christmas Tree, "
    "Mistletoe, Santa Tell Me, Underneath the Tree, Snowman, Merry Christmas, Frosty the Snowman, Carol of the Bells, "
    "",
 3: "El cant dels ocells, El noi de la mare, La pastora Caterina, A Betlem me'n vull anar, El desembre congelat, "
    "Hator hator=Ator ator, Olentzero=Olentzero buru handia, Santa Nit, Les dotze van tocant, "
    "Deck the Halls, Hark the Herald Angels Sing, God Rest Ye Merry Gentlemen, The First Noel=Noel, Away in a Manger, "
    "It's Beginning to Look a Lot Like Christmas, Have Yourself a Merry Little Christmas, Happy Xmas (War Is Over)=Happy Xmas, "
    "Do They Know It's Christmas, Wonderful Christmastime, Driving Home for Christmas, Merry Christmas Everyone, "
    "Fairytale of New York, Step into Christmas, Christmas Tree Farm, Blue Christmas, Santa Baby, Sleigh Ride, "
    "Winter Wonderland, Here Comes Santa Claus, A Holly Jolly Christmas=Holly Jolly Christmas, "
    "It's the Most Wonderful Time of the Year, O Tannenbaum=Oh árbol de Navidad, Christmas Lights, "
    "The Twelve Days of Christmas=Los doce días de Navidad, O Little Town of Bethlehem, Bajad pastorcillos, Ya viene la vieja, "
    "Tutaina, Run Rudolph Run, Little Saint Nick, Mary's Boy Child, One More Sleep",
 4: "Ding Dong Merrily on High, Good King Wenceslas, Angels We Have Heard on High, El Rorro",
 5: "",
},
"personaje_hora_aventuras": {
 1: "Finn=Finn el humano=Finn Mertens, Jake=Jake el perro, "
    "Princesa Chicle=Dulce Princesa=Princess Bubblegum=Bonnibel=Bonnibel Bubblegum=PB, "
    "Marceline=Marceline la reina de los vampiros=Marcy, Rey Hielo=Ice King=Simon=Simon Petrikov, "
    "BMO=Beemo=Bimo=Bmo, Princesa Bultos=Lumpy Space Princess=LSP=Princesa del Espacio Bultos=Princesa Grumosa, "
    "Lady Arcoíris=Lady Rainicorn=Lady, Gunter=Günter=Gúnter",
 2: "Princesa Flama=Flame Princess=Phoebe, Fionna, Cake, Mentita=Peppermint Butler=Mayordomo Menta=Mayordomo Mentita, "
    "Árbol Tronco=Tree Trunks=Tronquitos, Lich=el Lich, Canelito=Cinnamon Bun=Bollo de canela, "
    "Conde Limonagrio=Earl of Lemongrab=Lemongrab=Limonagrio, Hunson Abadeer=padre de Marceline, Magic Man=Hombre Mágico, "
    "Billy, Susan Strong, Martin=Martin Mertens=padre de Finn, Joshua, Margaret, Jermaine, Prismo, NEPTR, "
    "Betty=Betty Grof, Príncipe Chicle=Prince Gumball, Marshall Lee, Reina Hielo=Ice Queen, Rey Flama=Flame King, "
    "Fern, Guardias Banana=Banana Guards, Señor Cerdo=Mr. Pig, Jake Jr=Jake Junior, Charlie, T.V., Kim Kil Whan, Viola, "
    "Hechicera Cazadora=Huntress Wizard, Ricardio, Gumbald, Princesa Fantasma=Ghost Princess, Princesa Tortuga=Turtle Princess, "
    "Princesa Desayuno=Breakfast Princess, Princesa Slime=Slime Princess, Shoko, Ash, Abracadaniel",
 3: "Monocromicornio=Lord Monochromicorn, Golb, Orgalorg, Kee-Oth, Hambo, Schwabl, Sweet P=Sweet Pea, Choose Goose, "
    "Guardianes Chicle=Gumball Guardians, Neddy, Starchy, Rattleballs, Tiffany, "
    "Rey Gusano=Worm King, Rey de Ooo=King of Ooo, Duque de las Nueces",
 4: "",
 5: "",
},
"ciudad_argentina": {
 1: "Buenos Aires, Córdoba, Rosario, Mendoza, Mar del Plata, La Plata, Ushuaia, Bariloche=San Carlos de Bariloche, Salta, "
    "Tucumán=San Miguel de Tucumán",
 2: "Santa Fe, San Juan, Neuquén, Bahía Blanca, Jujuy=San Salvador de Jujuy, Corrientes, El Calafate, Puerto Madryn, "
    "Puerto Iguazú=Iguazú, Paraná, Posadas, Resistencia, San Luis, La Rioja, Catamarca=San Fernando del Valle de Catamarca, "
    "Santiago del Estero, Formosa, Río Gallegos, Comodoro Rivadavia, Trelew, Rawson, Viedma, Santa Rosa, Quilmes, "
    "Avellaneda, Lanús, Tigre, San Isidro, Luján, Villa Carlos Paz=Carlos Paz, Río Cuarto, Tandil, Río Grande, "
    "Lomas de Zamora, La Matanza, Morón, Pilar, Villa Gesell, Pinamar, Godoy Cruz",
 3: "San Justo, Merlo, Moreno, Olavarría, Necochea, Pergamino, Junín, Zárate, Campana, San Nicolás=San Nicolás de los Arroyos, "
    "Villa María, Rafaela, Venado Tuerto, Gualeguaychú, Concordia, San Rafael, El Chaltén, San Martín de los Andes, "
    "Villa La Angostura, Tilcara, Humahuaca, Cafayate, Purmamarca, Esquel, Miramar, San Fernando, Vicente López, "
    "Florencio Varela, Berazategui, Tres de Febrero, Hurlingham, Ituzaingó, José C. Paz, Escobar, Ezeiza, Banfield, "
    "Adrogué, Temperley, Ramos Mejía, Caseros, Castelar, Haedo, Olivos, Martínez, Bernal, Wilde, Sarandí, Berisso, Ensenada, "
    "Chascomús, Dolores, Azul, Tres Arroyos, Trenque Lauquen, Chivilcoy, Mercedes, San Pedro, Goya, Oberá, "
    "Caleta Olivia, Cipolletti, General Roca, Villa Mercedes, Alta Gracia, Cosquín, Villa General Belgrano, "
    "Tafí del Valle, Guaymallén, Luján de Cuyo, Maipú, Malargüe, Gaiman, Trevelin, El Bolsón, Las Grutas, Puerto Pirámides",
 4: "Coronel Suárez, Baradero, Bragado, Nueve de Julio=9 de Julio, Paso de los Libres, Eldorado, Puerto Deseado, "
    "Puerto San Julián=San Julián, Tolhuin, Plottier, Cutral Có, Zapala, Junín de los Andes, San Francisco, Jesús María, "
    "La Falda, Río Tercero, Bell Ville, Marcos Juárez, Reconquista, Esperanza, Santo Tomé, Villa Constitución, Casilda, "
    "Cañada de Gómez, Tartagal, Orán=San Ramón de la Nueva Orán, Metán, Palpalá, Tafí Viejo, Yerba Buena, Concepción, "
    "Termas de Río Hondo, La Banda, Chilecito, Andalgalá, Clorinda, Presidencia Roque Sáenz Peña=Sáenz Peña, Charata, "
    "Villa Ángela, Barranqueras, Las Heras, Tunuyán, Rivadavia, Caucete, Carmen de Patagones, San Antonio Oeste, "
    "Libertador General San Martín, San Pedro de Jujuy, Mina Clavero, Monte Hermoso, San Clemente del Tuyú, "
    "Santa Teresita, Mar de Ajó, Chacabuco, Lobos, Cañuelas, San Vicente, Brandsen, Gualeguay, Colón, Federación, "
    "Victoria, Villaguay, Mercedes de Corrientes, Ituzaingó de Corrientes, Apóstoles, Puerto Rico, Leandro N. Alem",
 5: "",
},
"animal_herbivoro": {
 1: "vaca=vacas, caballo=caballos, conejo=conejos, jirafa=jirafas, elefante=elefantes, cebra=cebras, oveja=ovejas, "
    "cabra=cabras, hipopótamo=hipopótamos=hipo, rinoceronte=rinocerontes, ciervo=ciervos=venado, koala=koalas, "
    "panda=oso panda=pandas, canguro=canguros, burro=burros=asno",
 2: "toro=toros, buey=bueyes, camello=camellos, dromedario, llama=llamas, alpaca, vicuña, guanaco, búfalo=búfalos, "
    "bisonte, yak, ñu=ñus, antílope, gacela=gacelas, impala, alce, reno=renos, corzo, gamo, cabra montés, "
    "rebeco=gamuza, muflón, tortuga=tortuga terrestre, cobaya=conejillo de indias=cuy=cobayo, chinchilla, liebre, "
    "castor, capibara=carpincho, tapir, manatí, mula, poni=pony, iguana, gorila, perezoso, okapi, "
    "oveja merina, cordero, ternero=ternera, potro, caracol, saltamontes, marmota, puercoespín, panda rojo, "
    "mamut, triceratops, diplodocus, brontosaurio, braquiosaurio, estegosaurio",
 3: "dugongo, wombat=uombat, wallaby, ualabí, órix=oryx, kudu=cudú, eland, nilgó, saiga, springbok, gacela de Thomson, "
    "dik-dik, topi, búfalo de agua, cebú, uro, megaterio, babosa, oruga, gusano de seda, pulgón, loro, periquito, "
    "canario, ganso=oca, cisne, paloma, cabrito, borrego, mono aullador, orangután, degú, "
    "jerbo, conejo de angora, elefante asiático, elefante africano, rinoceronte blanco, rinoceronte negro, "
    "hipopótamo pigmeo, jirafa reticulada, cebra de Grevy, caballo de Przewalski, onagro, asno salvaje, "
    "parasaurolophus, iguanodon, anquilosaurio, ankylosaurus, argentinosaurio, apatosaurio, cabra enana, "
    "tortuga gigante=tortuga de Galápagos, mariposa, abeja",
 4: "ñandú, guacamayo, cotorra, agutí, paca, mara, viscacha, pika, damán, hirax, takin, goral, serow, ibex, markhor, "
    "argali, tahr, gaur, banteng, anoa, bongo, sitatunga, gerenuk, duiker, kob, cobo, ciervo almizclero, muntíaco, "
    "chital, sambar, wapití, caribú, buey almizclero, berrendo, tapir malayo, rinoceronte de Sumatra, "
    "rinoceronte de Java, hipopótamo enano, kiang, cebra de montaña, cuaga, vaca marina de Steller, "
    "langosta del desierto, chicharra, cigarra, pulgón verde, escarabajo pelotero, tortuga mediterránea, "
    "tortuga mora, iguana verde, iguana marina, chuckwalla, lagarto cornudo",
 5: "",
},
"en_belen": {
 1: "Niño Jesús=Jesús=Jesusito=el niño=niño, Virgen María=María=la Virgen=Virgen, San José=José, "
    "buey=vaca=bueyes, mula=burro=burra=asno=mulita, Reyes Magos=los Reyes=reyes, pastores=pastor=pastorcillo=pastorcillos, "
    "ovejas=oveja=corderos=cordero, ángel=ángeles=angelito, estrella=estrella de Belén=estrella de Oriente=cometa, "
    "portal=pesebre=establo=cuadra, camellos=camello, caganer, musgo, río=papel de plata, castillo=castillo de Herodes=palacio de Herodes",
 2: "Melchor, Gaspar, Baltasar, Herodes=rey Herodes, lavandera=lavanderas, herrero, panadero=panadera, carpintero, "
    "pescador, leñador, hilandera, molino, puente, pozo, palmeras=palmera, casitas=casas=casa, fuego=hoguera, "
    "gallinas=gallina, gallo, patos=pato, cerdos=cerdo, perro=perros, pajes=paje, mercado, posada, arena, serrín, corcho, "
    "montañas=montaña, cascada, lago, huerto, pastora, paja=heno, luces=lucecitas, cuna, cueva, desierto, "
    "soldados romanos=romanos=soldados, regalos=oro, incienso, mirra, árboles, piedras, fuente, castañera, "
    "cabras=cabra, conejos=conejo, gansos=ocas=oca=ganso, puestos=puestos del mercado, carro, barca, cielo=cielo estrellado, luna",
 3: "Gloria=Gloria in excelsis Deo=cartel de gloria, ángel anunciador, Anunciación, anunciación a los pastores, "
    "aguador, alfarero, mujer con cántaro=cántaro, oasis, noria, muralla, puerta de la ciudad, centurión, legionarios, "
    "pastor dormido, zambomba, pandereta, gaita, pescadería, carnicero, posadero, matanza, ruinas, acueducto, "
    "tendedero, ropa tendida, leña, cesta=cestas, cántaros, ánforas, tinajas, huevos, quesos, pan, "
    "pescado, frutas, verduras, herrería, horno, taller de carpintero, faroles=farolillos, antorchas, "
    "corral, gallinero, pocilga, granja, molino de agua, molino de viento, papel de estraza, "
    "cartón piedra, purpurina, nieve, harina, figuritas=figuras, belenista, zagal, escriba, mercader, "
    "mendigo, tejedora, costurera, cabrero, vaquero, porquero, cazador, ermitaño",
 4: "huida a Egipto, matanza de los inocentes, empadronamiento=censo, adoración de los pastores, adoración de los Reyes, "
    "elefante, caballos, dromedarios, pavos reales, palomas, pájaros, ánades, peces, ranas, "
    "noria de agua, acequia, puente romano, templo, sinagoga, palacio, torre, ermita, cabaña, chozas, tiendas=jaimas, "
    "beduinos, lavadero, abrevadero, comedero, pila, pesebre de madera",
 5: "",
},
})
MANO.update({
"forma_coche": {
 1: "coche=coches=cochecito, carro=carros, buga=bugas, auto=autos, automóvil=automóviles, vehículo=vehículos, "
    "cacharro, máquina, turismo, bólido",
 2: "carraca, tartana, cafetera=cafetera rusa, trasto, nave, haiga, carromato, chatarra, cuatro latas, utilitario, "
    "buga tuneado, carricoche, coche patada, coche de San Fernando, burra, cochazo=cochaco, vehículo a motor, "
    "carrito, cascajo, lata, lata de sardinas, berlina, compacto, todoterreno=4x4, SUV, deportivo, "
    "descapotable=cabrio, monovolumen, ranchera=familiar, sedán, furgo=furgoneta, cupé=coupé",
 3: "car, voiture, macchina, wagen, carruaje, coche de línea, autito, cochito, coche de choque, biplaza, roadster, "
    "limusina, ranchera familiar, pick-up=pickup, todocamino, crossover, hatchback, diésel=diesel, eléctrico=coche "
    "eléctrico, híbrido, caballo de acero, carroza, cuatro ruedas, el 600=seiscientos, ataúd con ruedas, "
    "chocolatera, tanque, maquinón, carreta",
 4: "automotor, autocarro, automóvil de turismo, vehículo de motor, cochecillo, coche de alquiler, vehículo "
    "particular, coche de empresa, bólido de carreras, trastillo, cacharrito",
 5: "",
},
"tiene_tapon": {
 1: "botella=botellas, bañera, lavabo, fregadero, bolígrafo=boli, rotulador=rotuladores, pegamento, garrafa, "
    "vino=botella de vino, champán=cava=botella de cava, oído=oídos, tubo de pasta de dientes=pasta de "
    "dientes=dentífrico",
 2: "cantimplora, termo, botella de agua, botella de plástico, lata, brick=tetrabrik=cartón de leche, bote, tarro, "
    "frasco, perfume=colonia, champú, gel=gel de ducha, suavizante, detergente, lejía, ketchup, mayonesa, mostaza, "
    "aceite=botella de aceite=aceitera, vinagre=vinagrera, rueda=neumático=válvula, depósito de "
    "gasolina=coche=depósito, radiador, piscina, colchón hinchable, flotador, balón=pelota, pila=pila de la cocina, "
    "desagüe, ducha=plato de ducha, barril, tonel, bidón, petaca, biberón, cerveza=botellín=litrona, whisky=botella "
    "de whisky, ron, ginebra, jarabe, gotas, colirio, pintauñas=esmalte de uñas, corrector=Tipp-Ex, tipex, "
    "subrayador, típex, atasco, nariz",
 3: "barrica, damajuana, garrafón, cantarilla, porrón, bota de vino, botijo, jarra, decantador, alcuza, sifón, "
    "cartucho de tinta, tinta, pluma=pluma estilográfica, lápiz labial=pintalabios, rímel, tubo de crema, crema, "
    "protector solar, pegamento Imedio, silicona, pintura=bote de pintura, aguarrás, disolvente, aceite del "
    "coche=cárter, motor, bomba de agua, hidrante, boca de riego, extintor, bombona de butano=bombona, probeta, "
    "tubo de ensayo, matraz, pipeta, tapón de oídos=tapones para los oídos, batería, radiador del coche, vaso de "
    "expansión, líquido de frenos, anticongelante, embudo, termo de café, botella isotérmica, tupper, cubitera, "
    "bolsa de agua caliente=bolsa de agua, colchón de agua, piscina hinchable, colchoneta, barca hinchable, kayak, "
    "balsa, salvavidas, botella de oxígeno, fregona=cubo, regadera, pulverizador, spray, ambientador, gel "
    "hidroalcohólico, lentillas=líquido de lentillas, suero, vial, ampolla, vacuna, salero, pimentero, molinillo, "
    "aceitera de cristal, tarro de miel",
 4: "alambique, sentina, embornal, imbornal, sumidero, arqueta, alcantarilla, aljibe, cisterna, inodoro=váter, "
    "depósito de agua, termo eléctrico, caldera, purgador, radiador de calefacción, acuario=pecera, matraz "
    "Erlenmeyer, bureta, cubeta, tubo de silicona, cartucho de silicona, tubo de pegamento, bota de cuero, odre, "
    "pellejo, calabaza=cantimplora de calabaza, frasca, tubo de óleo, acuarela, tubo de crema de manos, roll-on, "
    "desodorante, licorera, botella de sidra=sidra, barco, casco del barco, bote salvavidas, depósito del avión, volcán, "
    "trombo, cañería, tubería",
 5: "",
},
"cancion_mariah": {
 1: "All I Want for Christmas Is You=All I Want for Christmas, Hero, We Belong Together, Without You, Fantasy, "
    "Always Be My Baby, Touch My Body, Obsessed, Emotions, Vision of Love",
 2: "Heartbreaker, Honey, Dreamlover, Someday, Love Takes Time, I'll Be There, Endless Love, One Sweet Day, My All, "
    "Butterfly, Shake It Off, Don't Forget About Us, Thank God I Found You, Breakdown, When You Believe, Through "
    "the Rain, Loverboy, Can't Let Go, Make It Happen, Anytime You Need a Friend, Never Too Far, I Still Believe, "
    "Joy to the World, Silent Night=Noche de paz, O Holy Night, Santa Claus Is Comin' to Town=Santa Claus Is Coming to Town, Christmas (Baby "
    "Please Come Home)=Baby Please Come Home, Oh Santa!=Oh Santa, Mistletoe, Infinity, Beautiful, #Beautiful, It's "
    "a Wrap, I Want to Know What Love Is, Bye Bye, I'll Be Lovin' U Long Time, Up Out My Face, Love Story, Migrate, "
    "Get Your Number, Boy (I Need You), Say Somethin', You're Mine (Eternal)=You're Mine, Triumphant, GTFO, With "
    "You, A No No, Fly Like a Bird, Sweetheart, Crybaby, The Roof, Petals, Thirsty, Cry, Dedicated, Portrait, Hark! "
    "The Herald Angels Sing=Hark the Herald Angels Sing, Jesus Born on This Day, Miss You Most (At Christmas "
    "Time)=Miss You Most, Here Comes Santa Claus, Jingle Bells, Auld Lang Syne, Little Drummer Boy, Christmas Time "
    "Is in the Air Again",
 3: "There's Got to Be a Way, Prisoner, I Don't Wanna Cry, You Need Me, Vanishing, All in Your Mind, Alone in Love, "
    "The Wind, Sent from Up Above, If It's Over, You're So Cold, So Blessed, To Be Around You, The Distance, "
    "Underneath the Stars, Melt Away, Long Ago, Forever, Daydream Interlude, Fourth of July, Close My Eyes, "
    "Whenever You Call, Babydoll, Outside, The Beautiful Ones, Bliss, Can't Take That Away (Mariah's Theme)=Can't "
    "Take That Away, Rainbow, After Tonight, Love Hangover, Reflections (Care Enough), Lead the Way, Didn't Mean to "
    "Turn You On, Last Night a DJ Saved My Life, Want You, If We, Clown, Lullaby, Bringin' On the Heartbreak, My "
    "Saving Grace, Subtle Invitation, Irresistible (Westside Connection), Mine Again, Circles, Stay the Night, One "
    "and Only, Your Girl, I Wish You Knew, I Stay in Love, For the Record, Side Effects, Cruise Control, "
    "H.A.T.E.U., Candy Bling, Standing O, Inseparable, Ribbon, More Than Just Friends, Betcha Gon' Know, Angels "
    "Cry, The Impossible, Auld Lang Syne (The New Year's Anthem), O Come All Ye Faithful, When Christmas Comes, Lil "
    "Snowman, Here Comes Santa Claus (Right Down Santa Claus Lane), Fall in Love at Christmas, Caution, 8th Grade, "
    "Giving Me Life, Stay Long Love You, Meteorite, You Don't Know What to Do, Cry., Supernatural, Camouflage, "
    "Money",
 4: "Don't Play That Song, I Am Free, When I Saw You, Looking In, Open Arms, Til the End of Time, Slipping Away, "
    "Everything Fades Away, Do You Think of Me, Here We Go Around Again, Do You Know Where You're Going To, Theme "
    "from Mahogany, The Roof (Back in Time), Did I Do That, Can You Hear Me, Jesus What a Wonderful Child, God Rest "
    "Ye Merry Gentlemen, The First Noel, Born Is the King, Gloria (In Excelsis Deo), MC2, Music Box",
 5: "",
},
"personaje_scooby": {
 1: "Scooby-Doo=Scooby Doo=Scooby, Shaggy=Norville Rogers=Norville, Vilma=Velma=Velma Dinkley, Daphne=Daphne Blake, "
    "Fred=Fred Jones, Scrappy-Doo=Scrappy Doo=Scrappy",
 2: "Máquina del Misterio=furgoneta=Mystery Machine, fantasma=fantasmas, monstruo=monstruos, Scooby Dum=Scooby-Dum, "
    "Yabba-Doo=Yabba Doo, el Caballero Negro=Caballero Negro, el Creeper=Creeper, el Hombre de Nieve=Yeti, Fantasma "
    "de Redbeard=Barbarroja, Capitán Cutler=fantasma del capitán Cutler, Charlie el robot=Charlie, el Lobo=hombre "
    "lobo, Momia=momia, Miner Forty-Niner=minero, Zombi=zombie, vampiro, Drácula, Frankenstein, bruja, Vincent Van "
    "Ghoul=Vincent Van Gool, Flim-Flam=Flim Flam, Red Herring=Arenque Rojo, galletas Scooby, Hex Girls=las Hex "
    "Girls",
 3: "Daphne Blake, Fred Jones, Velma Dinkley, Norville Shaggy Rogers, Scooby-Dee, Ruby-Doo, Skippy-Doo, Dixie-Doo, "
    "Howdy-Doo, Mumsy-Doo, Dada-Doo, Scooby-Dum, Weerd, Bogel, Space Kook=el kook espacial, Ghost Clown=payaso "
    "fantasma, Phantom Shadow, Tar Monster=monstruo de alquitrán, Ghost of Elias Kingston, Black Knight, Spooky "
    "Space Kook, Phantom Racer, Witch Doctor=brujo, Ten Thousand Volt Ghost=fantasma de diez mil voltios, Gator "
    "Ghoul, Snow Ghost, Mamba Zombie, Miner 49er, Creeper, Indian Witch Doctor, Professor Pericles=Pericles=Profesor Pericles, Mr. "
    "E=señor E, Angie Dinkley, Skip Jones, Dale Dinkley, Brad Chiles, Judy Reeves, Cyrus Borg, Nan Blake, Barty Blake, Maggie "
    "Rogers, alcalde Jones, Sheriff Stone, Hot Dog Water, Harlan Ellison, Marcie Fleach, Mystery Inc.=Misterios SA=Misterios "
    "S.A.=Mystery Incorporated",
 4: "Mamba Wamba, Emile Mondavaarious=Emile Mondavarious, Mondavarious, isla Spooky, Luna Ghost, Ghost of Captain Cutler, Batman, "
    "Robin, Los Globetrotters de Harlem=Harlem Globetrotters=Globetrotters, Don Knotts, Sonny y Cher, Los Tres Chiflados, Speed Buggy, Josie y las "
    "Melodías, Dynomutt, Blue Falcon, Kiss",
 5: "",
},
"ciudad_china": {
 1: "Pekín=Beijing, Shanghái=Shanghai, Hong Kong, Wuhan, Macao=Macau, Cantón=Guangzhou, Shenzhen",
 2: "Chongqing, Tianjin, Chengdu, Xi'an=Xian, Nankín=Nanjing=Nanking, Hangzhou, Harbin, Shenyang, Lhasa, Suzhou, Qingdao, "
    "Dalian, Xiamen, Kunming, Guilin, Wenzhou, Yiwu, Changsha, Zhengzhou, Jinan, Hefei, Fuzhou, Nanning, Urumqi, "
    "Lanzhou, Taiyuan, Shijiazhuang, Changchun, Hohhot, Ningbo, Dongguan, Foshan, Zhuhai, Sanya, Kashgar, Luoyang, "
    "Datong, Pingyao, Lijiang, Dali, Kaifeng, Wuxi, Guiyang, Nanchang, Xining, Yinchuan, Haikou, Taipei",
 3: "Shantou, Zhongshan, Huizhou, Jiangmen, Zhaoqing, Changzhou, Nantong, Yangzhou, Xuzhou, Lianyungang, Yantai, "
    "Weifang, Zibo, Linyi, Weihai, Tangshan, Baoding, Qinhuangdao, Handan, Anshan, Fushun, Jilin, Daqing, Qiqihar, "
    "Baotou, Ordos, Xianyang, Baoji, Yan'an, Tianshui, Dunhuang, Jiayuguan, Turpan, Hami, Korla, Yining, Shigatse, "
    "Zhangjiajie, Yueyang, Hengyang, Zhuzhou, Xiangtan, Yichang, Xiangyang, Jingzhou, Shiyan, Jiujiang, Ganzhou, "
    "Jingdezhen, Quanzhou, Zhangzhou, Putian, Wuyishan, Huangshan, Wuhu, Anqing, Bengbu, Mianyang, Leshan, "
    "Emeishan, Zigong, Yibin, Luzhou, Zunyi, Liuzhou, Beihai, Yangshuo, Shaoxing, Jiaxing, Huzhou, Taizhou, Jinhua, "
    "Zhoushan, Shaoguan, Zhanjiang, Maoming, Shangrao, Pingxiang, Anyang, Xinxiang, Nanyang, Shangqiu, Qufu, "
    "Tai'an, Chengde, Zhangjiakou, Shanhaiguan, Dandong, Yanji, Mudanjiang, Manzhouli, Hulunbuir, Jiuzhaigou, "
    "Shangri-La=Zhongdian, Xishuangbanna=Jinghong, Kowloon",
 4: "Cangzhou, Langfang, Xingtai, Hengshui, Chenzhou, Loudi, Changde, Yiyang, Shaoyang, Huaihua, Xiaogan, "
    "Huanggang, Xianning, Ezhou, Huangshi, Jingmen, Suizhou, Enshi, Ji'an, Yichun, Fuzhou de Jiangxi, Xinyu, "
    "Yingtan, Sanming, Nanping, Longyan, Ningde, Chuzhou, Lu'an, Fuyang, Huainan, Huaibei, Ma'anshan, Tongling, "
    "Chizhou, Xuancheng, Bozhou, Suzhou de Anhui, Suqian, Huai'an, Yancheng, Zhenjiang, Taizhou de Jiangsu, Dezhou, "
    "Liaocheng, Binzhou, Dongying, Rizhao, Zaozhuang, Jining, Heze, Pingdingshan, Jiaozuo, Hebi, Puyang, Xuchang, "
    "Luohe, Sanmenxia, Xinyang, Zhoukou, Zhumadian, Jiyuan, Changzhi, Jincheng, Shuozhou, Jinzhong, Yuncheng, "
    "Xinzhou, Linfen, Lüliang, Yangquan, Chifeng, Tongliao, Wuhai, Ulanqab, Bayannur, Benxi, Jinzhou, Yingkou, "
    "Fuxin, Liaoyang, Panjin, Tieling, Chaoyang, Huludao, Siping, Liaoyuan, Tonghua, Baishan, Songyuan, Baicheng, "
    "Jixi, Hegang, Shuangyashan, Yichun de Heilongjiang, Jiamusi, Qitaihe, Heihe, Suihua, Karamay, Aksu, Hotan, "
    "Altay, Golmud, Delingha, Nyingchi, Qamdo, Gyantse, Panzhihua, Deyang, Guangyuan, Suining, Neijiang, Nanchong, "
    "Meishan, Guang'an, Dazhou, Ya'an, Bazhong, Ziyang, Xichang, Kangding, Anshun, Liupanshui, Tongren, Bijie, "
    "Kaili, Duyun, Qujing, Yuxi, Baoshan, Zhaotong, Pu'er, Lincang, Chuxiong, Mengzi, Wenshan, Ruili, Tengchong, "
    "Guigang, Yulin, Baise, Hezhou, Hechi, Wuzhou, Qinzhou, Fangchenggang, Chongzuo, Laibin, Sanshui, Shunde, "
    "Jieyang, Chaozhou, Meizhou, Heyuan, Shanwei, Yangjiang, Qingyuan, Yunfu, Danzhou, Qionghai, Wenchang, Wanning, "
    "Wuwei, Zhangye, Jiuquan, Pingliang, Qingyang, Dingxi, Longnan, Baiyin, Jinchang, Shizuishan, Wuzhong, Guyuan, "
    "Zhongwei, Hanzhong, Ankang, Shangluo, Weinan, Tongchuan, Yulin de Shaanxi, Lishui, Quzhou, Kunshan, Jiangyin, "
    "Zhangjiagang",
 5: "",
},
"animal_carnivoro": {
 1: "león=leones, tigre=tigres, lobo=lobos, tiburón=tiburones, cocodrilo=cocodrilos, oso=osos, leopardo, guepardo, "
    "águila=águilas, perro=perros, gato=gatos, hiena=hienas, jaguar, zorro=zorros, serpiente=serpientes",
 2: "pantera, puma, lince=lince ibérico, orca=orcas, foca, león marino, morsa, oso polar, oso pardo, caimán, "
    "aligátor, tiburón blanco, tiburón martillo, piraña, barracuda, buitre, halcón, búho, lechuza, gavilán, cóndor, "
    "comadreja, hurón, nutria, visón, marta, garduña, tejón, mapache, coyote, chacal, licaón, dingo, suricata, "
    "mangosta, demonio de Tasmania, gato montés, ocelote, serval, caracal, leopardo de las nieves, pantera negra, "
    "gineta, araña=arañas, escorpión=alacrán, mantis=mantis religiosa, libélula, ciempiés, rana, sapo, camaleón, "
    "dragón de Komodo, varano, anaconda, pitón, boa, cobra, víbora, pulpo, calamar, medusa, estrella de mar, "
    "pingüino, pelícano, gaviota, garza, cigüeña, martín pescador, delfín, cachalote, murciélago, erizo, topo, "
    "musaraña, oso hormiguero, tarántula, pulga, garrapata, ser humano=hombre, T-Rex=tiranosaurio=Tyrannosaurus "
    "rex, velociraptor, carcharodon, megalodón",
 3: "glotón, armiño, turón, rata almizclera, fosa, civeta, zorro ártico, zorro del desierto=fénec, lobo ibérico, "
    "lobo gris, lobo marino, elefante marino, leopardo marino, oso negro, oso malayo, oso de anteojos, gato de "
    "Pallas=manul, gato salvaje, lince boreal, lince rojo, jaguarundí, margay, gato pescador, nutria gigante, "
    "nutria marina, tejón de la miel=ratel, zorrillo=mofeta, coatí, cocodrilo del Nilo, gavial, cocodrilo marino, "
    "tortuga caimán, tortuga mordedora, salamandra, tritón, ajolote, mamba negra, taipán, serpiente de cascabel, "
    "culebra, lagarto, iguana marina, monstruo de Gila, águila real, águila imperial, águila calva, "
    "quebrantahuesos, milano, ratonero, azor, cernícalo, alcotán, halcón peregrino, búho real, cárabo, mochuelo, "
    "autillo, alcaudón, cormorán, frailecillo, alcatraz, petrel, albatros, skúa=págalo, garcilla, avetoro, marabú, "
    "secretario=pájaro secretario, kookaburra, correcaminos, anguila, morena, congrio, rape, pez espada, atún, "
    "bonito, merluza, lucio, perca, siluro, pez tigre, pez león, pez escorpión, raya, manta, tiburón toro, tiburón "
    "tigre, tiburón ballena, pez payaso, sepia, nautilo, caracola, cono, anémona, coral, hidra, sanguijuela, "
    "planaria, escolopendra, solífugo, viuda negra, mantis orquídea, escarabajo tigre, mariquita, avispa, avispón, "
    "hormiga legionaria, atrapamoscas=planta carnívora=Venus atrapamoscas, drosera, nepenthes, sarracenia, ballena "
    "asesina, narval, beluga, foca leopardo, tilacino=lobo de Tasmania, quoll, dunnart, allosaurio, espinosaurio, "
    "giganotosaurio, carnotauro, baryonyx, dilofosaurio, troodon, mosasaurio, plesiosaurio",
 4: "tigre de Bengala, tigre siberiano, tigre de Sumatra, león asiático, león blanco, pantera nebulosa, gato "
    "dorado, gato de Geoffroy, gato andino, gato de las arenas, gato patinegro, gato rubiginoso, zorro gris, zorro "
    "rojo, zorro de Darwin, zorro orejudo, perro mapache, perro de monte, lobo de crin, dhole=cuón, lobo etíope, "
    "chacal dorado, hiena parda, hiena rayada, proteles=lobo de tierra, nutria europea, nutria de río, comadreja de "
    "Siberia, marta cibelina, marta pescadora, hurón de patas negras, mangosta egipcia, meloncillo, suricato, "
    "lingsang, falanger, garra, dasiuro, numbat, equidna, ornitorrinco, pingüino emperador, pingüino rey, págalo "
    "grande, gaviota patiamarilla, fumarel, charrán, pigargo, águila pescadora, águila arpía, águila marcial, "
    "águila coronada, buitre leonado, buitre negro, alimoche, caracara, gavilán colirrojo, elanio, aguilucho, "
    "halcón de Eleonora, esmerejón, lechuza común, búho nival, pez gato, pez tigre goliat, pez lobo, pez sapo, pez "
    "linterna, pez víbora, rape abisal, barracuda gigante, pejesapo, rodaballo, lenguado, mero, dorada, lubina, pez "
    "aguja, aguja, marlín, pez vela, wahoo, calamar gigante, calamar de Humboldt, pulpo de anillos azules, avispa "
    "de mar, carabela portuguesa, estrella corona de espinas, cangrejo, langosta, bogavante, gamba mantis=galera, "
    "escorpión emperador, araña lobo, araña saltarina, araña reclusa, araña de jardín, tejedora, carábido, ditisco, "
    "chinche asesina, hormiga bala, hormiga león, crisopa, sírfido, asílido, efímera, Smilodon=tigre dientes de "
    "sable=dientes de sable, oso cavernario, lobo terrible, león cavernario, hyaenodon, andrewsarchus, ave del "
    "terror, Utahraptor, Deinonychus, Megaraptor, Ceratosaurus, Albertosaurus",
 5: "",
},
"en_castillo": {
 1: "torre=torres, muralla=murallas, foso, puente levadizo, rey, reina, princesa, príncipe, caballero=caballeros, "
    "armadura=armaduras, trono, dragón, mazmorra=mazmorras, almenas, soldados=guardias, espadas=espada",
 2: "torreón, torre del homenaje, patio de armas, rastrillo, portón=puerta, puerta principal, almena, aspilleras, "
    "saeteras, atalaya, adarve, barbacana, matacán, garita, escudo=escudos, lanza, arco=arcos, flechas, ballesta, "
    "catapulta, cañón=cañones, ariete, bandera=banderas=estandarte, escudo de armas, tapices, chimenea, antorchas, "
    "velas, candelabros, lámparas de araña, gran salón=salón del trono=salón, banquete, comedor, cocina, bodega, "
    "capilla, biblioteca, dormitorios=habitaciones, cama con dosel, escaleras de caracol=escalera de caracol, "
    "pasadizos secretos=pasadizo secreto=túnel, calabozo, celdas, prisioneros, cadenas, grilletes, potro=potro de "
    "tortura, verdugo, bufón, juglar, trovador, mago, brujo, bruja, fantasma=fantasmas, nobles, duque, conde, "
    "marqués, señor feudal, dama, doncella, criados=sirvientes, mayordomo, cocinero, escudero, paje, arquero, "
    "centinela, caballos=caballo, establos=cuadras, herrero, herrería, armería, pozo, aljibe, jardín, huerto, "
    "almacén, granero, cripta, tumba, panteón, campanario, reloj, vidrieras, ventanas, balcón, terraza, corona, "
    "cetro, tesoro, joyas, cofre, monedas, oro, cuadros=retratos, alfombras, cortinas, piedra=piedras, murciélagos, "
    "ratas, arañas",
 3: "alcázar, alcazaba, ciudadela, fortaleza, baluarte, bastión, revellín, cubo, merlones, troneras, buhedera, "
    "poterna, postigo, puerta falsa, rampa, contrafuerte, liza, palenque, camino de ronda, cortina=lienzo de "
    "muralla, foso seco, foso con agua, empalizada, plaza de armas, cuerpo de guardia, sala de armas, sala "
    "capitular, salón de los espejos, galería, claustro, oratorio, sacristía, despensa, horno, lagar, molino, "
    "cisterna, letrina=letrinas, orinal, bacinilla, tapiz, cota de malla, yelmo, casco, guantelete, peto, "
    "escarcela, gola, maza, mangual, hacha, alabarda, pica, mandoble, daga, puñal, trabuquete=trebuchet=fundíbulo, "
    "mangonel, balista, torre de asedio, aceite hirviendo, brea, pez hirviendo, heraldo, heraldista, alférez, "
    "condestable, alcaide, castellano, gobernador, mayordomo mayor, chambelán, dama de compañía, aya, nodriza, ama "
    "de llaves, lavandera, costurera, mozo de cuadra, palafrenero, halconero, cetrero, halcones, perros de "
    "caza=lebreles, montero, ballestero, monje, capellán, obispo, alquimista, astrólogo, sótano, buhardilla, "
    "desván, trastero, armario ropero, baúl, arcón, reclinatorio, cruz, crucifijo, espejo, tocador, chimenea de "
    "piedra, leña, fogón, caldero, olla, jarras, copas, cálices, vino, hidromiel, pan, carne asada, jabalí, faisán, "
    "cisne, pavo real, ciervo=cabezas de ciervo=trofeos de caza, estatuas, bustos, columnas, arcos de herradura, "
    "bóvedas, artesonado, azulejos, mosaicos, fuente, laberinto, puente, almenara, heráldica, sello, lacre, "
    "pergamino, pluma, tintero, torre de vigilancia, picota, horca, cepo, doncella de hierro, rueda de tortura, telarañas, turistas, visitas guiadas, tienda de recuerdos",
 4: "torre albarrana, torre pentagonal, coracha, falsabraga, glacis, escarpa, contraescarpa, camisa, alambor, "
    "ladronera, tambor, hornabeque, cortadura, rastrillo de hierro, puerta acodada, puerta en recodo, torre de "
    "flanqueo, cadahalso, cadalso, pozo de nieve, nevero, bodega de vino, despensa de grano, palomar, colmenas, "
    "pajar, abrevadero, caballeriza, picadero, lizas de torneo, justa, torneo, dosel, tálamo, estrado, guadamecí, "
    "cordobán, tapiz flamenco, arquibanco, bargueño, sitial, faldistorio, candil, velón, tea, hachón, lucerna, "
    "brasero, morillos, atizador, fuelle, salero, aguamanil, jofaina, lavamanos, cántaro, odre, barril, tonel, "
    "peón, villano, siervo, vasallo, mesnada, hueste, caballero templario=templarios, caballero de Santiago, "
    "cruzado, sarraceno, moro, almogávar, condesa, baronesa, infanta, infante, regente, valido, consejero, "
    "escribano, notario, tesorero, juez, recaudador, carcelero, torturador, espía, embajador, mensajero",
 5: "",
},
"forma_casa": {
 1: "casa=casas, hogar, vivienda, piso, keli=queli, choza, chabola, mansión, chalet=chalé, domicilio, morada, "
    "residencia, apartamento, cabaña, nido, techo",
 2: "casita, casoplón=casoplon, casona, caserío, caserón, palacio, castillo, cuchitril, zulo, cueva, guarida, "
    "refugio, madriguera, cobijo, albergue, alojamiento, inmueble, propiedad, finca, chozo, barraca, cortijo, "
    "masía, pazo, alquería, villa, adosado, unifamiliar, dúplex=duplex, ático, estudio, loft, bajo, buhardilla, "
    "habitáculo, aposento, estancia, hábitat, cuatro paredes, mi casa, la casa, home, house, maison, casa de campo, "
    "segunda residencia, apartamento de playa, choza de madera, barracón, iglú, tienda de campaña, caravana, "
    "autocaravana, bungaló=bungalow, cabaña de madera, palacete, quinta, hacienda, rancho, chabolo, pisito, piso "
    "patera, cubil, antro, tugurio, pocilga, nidito de amor, picadero",
 3: "lar, solar, fogar, techumbre, abrigo, asilo, posada, mesón, fonda, hospedaje, pensión, hostal, mi palacio, mi "
    "castillo, mi reino, el nido, nidito, búnker, cuartel general, keo, kely, queo, quely, chamizo, covacha, "
    "tabuco, zahúrda, kelo, barraca valenciana, palloza, hórreo, borda, cabaña de pastor, refugio de montaña, casa "
    "cueva, casa rural, casa de pueblo, casa solariega, casa señorial, casa de vecinos, corrala, apartotel, "
    "residencia de estudiantes, colegio mayor, piso compartido, piso de estudiantes, domus, insula, villa romana, "
    "tipi, yurta, jaima, palafito, ruca, bohío, maloca, techo propio, nido familiar, casa de mis padres, keli de "
    "mis viejos, dacha, chalet adosado, pareado, cortijada, granja",
 4: "mansión señorial, morada eterna, chiribitil, zaquizamí, cubículo, hogar dulce hogar, home sweet home, casal, "
    "casalicio, casería, casucha, casuca, casilla, domicilio fiscal, domicilio habitual, residencia habitual, "
    "vivienda habitual, primera vivienda, vivienda de protección oficial=VPO, piso de protección oficial, "
    "infravivienda, okupa=casa okupa, covachuela, choza de paja, hogar familiar, solar familiar, techo familiar, "
    "lares, penates, lares y penates, nidal, domicilio conyugal, residencia oficial",
 5: "",
},
"tiene_puas": {
 1: "erizo=erizos, puercoespín=puercoespines, cactus=cactos, peine=peines, rosa=rosal=rosas, tenedor, "
    "cepillo=cepillo de pelo, erizo de mar, castaña=erizo de castaña=castaño, rastrillo, alambre de "
    "espino=alambrada=alambre de púas",
 2: "zarza=zarzamora, chumbera=higo chumbo, cardo, pez globo, pez erizo, equidna, tenrec, guitarra=púa de guitarra, "
    "pincho=pinchos, collar de pinchos=collar de perro, muñequera de pinchos, chupa de cuero con pinchos, bota de "
    "fútbol=tacos, zapatillas de clavos=clavos, neumáticos de clavos, tachuelas, puercoespín de mar, estrella de "
    "mar, espinas, piña, pino=piña de pino, acebo, ortiga, aloe vera, agave, pita, maza=maza medieval, lucero del "
    "alba, mangual, escudo de pinchos, cinturón de pinchos, pulsera de pinchos, "
    "dinosaurio=estegosaurio=anquilosaurio, Sonic, Bowser, cepillo de dientes, cepillo de barrer=escoba, peine de "
    "púas, cepillo de púas, carda, grada, rastra, tenedor de barbacoa, corona de espinas, almohadilla de "
    "alfileres=acerico, tacos de escalada=crampones, rodillo de masaje, pelota de masaje=pelota de pinchos, "
    "esterilla de pinchos=esterilla de acupresión, durián, castaño de Indias, kiwano=melón cornudo",
 3: "espino, endrino, majuelo, acacia, aliaga, tojo, aulaga, retama espinosa, agracejo, escaramujo=rosal silvestre, "
    "zarzaparrilla, cambrón, azufaifo, limonero, naranjo, ciruelo silvestre, olivo silvestre=acebuche, enebro, "
    "cardo borriquero, cardo mariano, cardo corredor, alcachofa, cardo de huerta=cardo, acanto, eringio, cardencha, "
    "abrojo, bardana, lampazo, cadillo, pez escorpión, pez león, pez sapo, cabracho, rascacio, araña de mar=pez "
    "araña, raya=pez raya, pastinaca, tiburón espinoso, galludo, pez gato, erizo de mar violeta, cangrejo real, "
    "centolla, langosta, oruga urticante=procesionaria, puercoespín africano, erizo europeo, erizo pigmeo, "
    "moloch=diablo espinoso, lagarto cornudo, iguana, camaleón de Jackson, anquilosaurio, estegosaurio, "
    "kentrosaurio, Pinhead, Sandslash=Jolteon=Cacnea, Sonic the Hedgehog, Knuckles, Shadow, Espinete, valla de "
    "pinchos, verja, puerta con pinchos, pinchos antipalomas, cepillo metálico, cepillo de alambre, cardador, peine "
    "de cardar, peineta, horquilla, tenedor de postre, trinchador, tridente, horca, bieldo, espuela=espuelas, "
    "cilicio, erizo checo, abrojo militar, tachuela, chincheta, ropa punk, cresta punk, pulsera punk, chaleco con "
    "tachas, cinturón de tachas, bota de tachas, rulo=rulos, cepillo redondo, peine afro",
 4: "ocotillo, nopal, opuntia, saguaro, biznaga, cactus barril, cactus erizo, euforbia, ágave azul, yuca, sisal, "
    "aloe, mammillaria, echinocactus, ferocactus, cereus, pino piñonero, abeto, pinsapo, araucaria, acebo "
    "silvestre, espino albar, espino negro, espino amarillo, acacia de tres espinas=gleditsia, robinia=falsa "
    "acacia, bugambilia=buganvilla, zarza mora, frambueso, grosellero espinoso, cardo estrellado, cardo santo, "
    "onopordo, centaurea, galactites, alcaucil, erizo de tierra, tenrec erizo, tenrec rayado, ratón espinoso, rata "
    "espinosa, puercoespín crestado, coendú, ursón, equidna de hocico largo, lagarto espinoso, iguana del desierto, "
    "varano cola espinosa, pez ballesta, pez cirujano, pez unicornio, pez piedra, pez erizo de manchas, pez globo "
    "tigre=fugu, rascasa, escorpina, cabracho rojo, pez araña, erizo de mar negro, erizo de mar flor, diadema, "
    "cidaris, estrella de mar espinosa, oruga de pavón, oruga de la procesionaria, langosta espinosa, chinche "
    "espinosa, membrácido, saltamontes espinoso",
 5: "",
},
"cancion_amaral": {
 1: "Sin ti no soy nada, Como hablar=Cómo hablar, Marta Sebas Guille y los demás, El universo sobre mí, Días de verano, "
    "Salir corriendo, Toda la noche en la calle, Te necesito",
 2: "Moriría por vos, Revolución, Hacia lo salvaje, Kamikaze, Estrella de mar, Rosa de la paz, Resurrección, Big Bang, "
    "Esta madrugada, Tarde para cambiar, Biarritz, En sólo un segundo=En solo un segundo, Ya no quiero verte, Llévame muy lejos, "
    "Una pequeña parte del mundo, Gato negro dragón rojo=Gato negro",
 3: "Mi alma perdida, Rara, Ratonera, Lo que nos mantiene unidos, Cuando suba la marea, Un día más, Bien alto, Subidón, "
    "Nocturnal, Santa Lucía, Unas veces se gana y otras se pierde, No sé qué hacer con mi vida, Ondas en el lago, "
    "El blues de la generación perdida",
 4: "",
 5: "",
},
"personaje_malcolm": {
 1: "Malcolm, Reese, Dewey, Francis, Lois, Hal, Jamie=bebé Jamie",
 2: "Stevie=Stevie Kenarban, Craig=Craig Feldspar, Piama=Piama Tananahaakna, Otto, Gretchen, Ida=abuela Ida=la abuela=abuela, "
    "Victor=abuelo Victor=el abuelo=abuelo, Spangler=comandante Spangler=Edwin Spangler, Lavernia=Herkabe=Lavernia Herkabe=señora Herkabe",
 3: "Kitty=Kitty Kenarban, Abe=Abe Kenarban, Cynthia, Eric, Caroline=Caroline Miller=señorita Miller, Dabney, Lloyd, "
    "Krelboynes=Krelboyne=los Krelboynes, Jessica, Julie, Walter, Susan",
 4: "",
 5: "",
},
"ciudad_marruecos": {
 1: "Marrakech=Marrakesh=Marraquech, Casablanca, Rabat, Fez=Fes, Tánger=Tanger, Tetuán=Tetuan, Agadir, "
    "Chefchaouen=Xauen=Chaouen",
 2: "Mequinez=Meknes=Mequínez, Esauira=Essaouira=Mogador, Uarzazate=Ouarzazate, Nador, Alhucemas=Al Hoceima, "
    "Larache, Arcila=Asilah, Oujda=Uchda, Kenitra, Salé, Mohammedia, El Jadida=Mazagán, Safi, Tiznit, Taroudant, "
    "Erfoud, Merzouga, Errachidia, Zagora, Ifrán=Ifrane, Beni Mellal, Khouribga, Settat, Taza, Guelmim, Tan-Tan, "
    "Laayoune, Dakhla, Sidi Ifni=Ifni, Tarfaya, Rincón=M'diq, Fnideq=Castillejos, Martil=Río Martín, "
    "Alcazarquivir=Ksar el-Kebir, Khenifra, Azrou, Midelt, Tinerhir=Tinghir, Ait Ben Haddou",
 3: "Berkane, Saidia, Taourirt, Guercif, Jerada, Figuig, Bouarfa, Rissani, Tinejdad, Goulmima, Boumalne Dades, "
    "Kalaat M'Gouna, Skoura, Agdz, Tata, Akka, Foum Zguid, Tafraout, Inezgane, Ait Melloul, Biougra, Oulad Teima, "
    "Taliouine, Ouarzazate, Amizmiz, Asni, Imlil, Ourika, Tahanaout, Chichaoua, Imintanoute, El Kelaa des Sraghna, "
    "Ben Guerir, Youssoufia, Essaouira, Sidi Kaouki, Oualidia, Azemmour, Berrechid, Benslimane, Skhirat, Temara, "
    "Tiflet, Khemisset, Sidi Kacem, Sidi Slimane, Souk El Arbaa, Moulay Bousselham, Ouezzane, Bab Taza, Oued Laou, "
    "Targuist, Imzouren, Driouch, Zaio, Selouane, Al Aroui, Midar, Sefrou, Bhalil, Imouzzer, Moulay Idriss, El "
    "Hajeb, Boulemane, Missour, Guigou, Esmara, Assa, Zag",
 4: "Had Kourt, Mechra Bel Ksiri, Arbaoua, Jemaat Shaim, Sebt Gzoula, Sidi Bennour, Zemamra, Khemis Zemamra, Oulad "
    "Frej, El Brouj, Ben Ahmed, Kasba Tadla, Fquih Ben Salah, Souk Sebt, Ouled Ayad, Azilal, Demnate, Ouaouizeght, "
    "Bin el Ouidane, Zaouiat Cheikh, Mrirt, Aguelmous, Itzer, Rich, Tounfite, Imilchil, Aghbala, Tamegroute, "
    "Mhamid, Tagounite, Alnif, Tazzarine, N'Kob, Ouled Berhil, Igherm, Anza, Taghazout, Tamraght, Aourir, Imsouane, "
    "Tamanar, Smimou, Had Draa, Talmest, Sidi Mokhtar, Mzouda, Sidi Rahal, Tamelelt, Attaouia, Laattaouia, Sidi "
    "Yahya El Gharb, Dar Gueddari, Jorf El Melha, Karia Ba Mohamed, Tissa, Taounate, Ghafsai, Aknoul, Tahla, Oued "
    "Amlil, Matmata, Ain Leuh, Timahdite, Ain Taoujdate, Sebaa Aioun, Agourai, Moulay Yacoub",
 5: "",
},
"animal_iberico": {
 1: "lince=lince ibérico, lobo=lobo ibérico, oso=oso pardo, águila=águila imperial=águila imperial ibérica, "
    "toro=toro bravo, jabalí=jabalíes, ciervo=venado, cabra montés=cabra montesa, zorro, conejo, liebre, "
    "buitre=buitre leonado",
 2: "gato montés, gineta, meloncillo, tejón, nutria, garduña, marta, comadreja, turón, visón europeo=visón, armiño, "
    "corzo, gamo, rebeco=sarrio, muflón, arrui, erizo, topo, musaraña, desmán=desmán ibérico=desmán de los "
    "Pirineos, lirón, lirón careto, ardilla=ardilla roja, rata de agua, ratón de campo, murciélago, "
    "quebrantahuesos, buitre negro, alimoche, águila real, águila perdicera, águila culebrera, águila calzada, "
    "milano real=milano, milano negro, halcón peregrino=halcón, cernícalo, búho real, lechuza, mochuelo, cárabo, autillo, "
    "cigüeña=cigüeña blanca, cigüeña negra, grulla, flamenco, garza, avutarda, sisón, perdiz=perdiz roja, codorniz, "
    "urogallo, faisán, abubilla, abejaruco, carraca, oropéndola, martín pescador, golondrina, vencejo, gorrión, "
    "jilguero, verdecillo, petirrojo, mirlo, urraca, cuervo, grajilla, chova, arrendajo, pito real, pájaro "
    "carpintero, pato=ánade real, focha, somormujo, gaviota, cormorán, garcilla bueyera, calamón, malvasía, porrón, "
    "cerceta, pardela, frailecillo, víbora, culebra, culebra de escalera, culebra bastarda, lagarto ocelado, "
    "lagartija, salamanquesa, eslizón, camaleón común=camaleón, galápago, tortuga mora, tortuga mediterránea, "
    "salamandra, tritón, sapo, rana, sapo partero, ranita de San Antonio=rana de San Antonio, gallipato, trucha, barbo, carpa, tenca, "
    "anguila, lucio, black bass, siluro, cangrejo de río, esturión, boga, lince de Doñana, burro=asno=burro "
    "zamorano, caballo=caballo andaluz=pura raza española, poni asturcón=asturcón, oveja merina=merina, cerdo "
    "ibérico=cerdo, vaca, toro de lidia, mastín, podenco, galgo",
 3: "lobo de Sierra Morena, oso cantábrico, oso de los Pirineos, cabra pirenaica=bucardo, íbice, ciervo ibérico, "
    "rebeco cantábrico, cabra montés de Gredos, gato montés europeo, visón americano, mapache, lirón gris, topillo, "
    "topillo de Cabrera, topillo nival, ratón espiguero, musgaño, musarañita, rata negra, murciélago de herradura, "
    "murciélago ratonero, nóctulo, orejudo, murciélago de cueva, águila pescadora, águila de Bonelli, aguilucho "
    "cenizo, aguilucho lagunero, azor, gavilán, ratonero=busardo, halcón de Eleonora, cernícalo primilla, alcotán, "
    "esmerejón, elanio azul, búho chico, búho campestre, lagópodo alpino=perdiz nival, ganga, ortega, alcaraván, "
    "chorlito, avefría, cigüeñuela, avoceta, espátula, morito, garza imperial, martinete, avetoro, garcilla "
    "cangrejera, garceta, cerceta pardilla, focha moruna, porrón pardo, malvasía cabeciblanca, flamenco común, pato "
    "colorado, pardela balear, paíño, alca, arao, alcatraz, gaviota de Audouin, charrán, fumarel, treparriscos, "
    "chova piquirroja, chova piquigualda, acentor, pechiazul, ruiseñor, curruca, mosquitero, colirrojo, collalba, "
    "roquero, alcaudón, escribano, pinzón, verderón, piquituerto, camachuelo, carbonero, herrerillo, mito, "
    "agateador, trepador azul, picapinos, pico mediano, pito negro, torcecuello, cuco, críalo, chotacabras, "
    "alondra, cogujada, calandria, terrera, bisbita, lavandera, mirlo acuático, estornino, estornino negro, "
    "rabilargo, cuervo grande, víbora hocicuda, víbora áspid, víbora de Seoane, culebra de collar, culebra "
    "viperina, culebra lisa, culebra de herradura, lagarto verdinegro, lagarto verde, lagartija ibérica, lagartija "
    "colilarga, lagartija colirroja, salamanquesa rosada, eslizón tridáctilo, culebrilla ciega, galápago europeo, "
    "galápago leproso, tortuga boba, salamandra rabilarga, tritón jaspeado, tritón pigmeo, tritón ibérico, sapo "
    "corredor, sapo de espuelas, sapillo pintojo, rana patilarga, rana común, jarabugo, fartet, samaruc, salinete, "
    "colmilleja, cacho, bermejuela, calandino, pardilla, lamprea, sábalo, salmón, reo, mújol, escarabajo pelotero, "
    "ciervo volante, mantis, saltamontes, cigarra, luciérnaga, mariposa isabelina, mariposa macaón, apolo, abeja, "
    "avispa, alacrán, escolopendra, tarántula ibérica, gallo de pelea, pollino, mulo, caballo de Losino, pottoka, "
    "jaca navarra, garrano, vaca tudanca, vaca asturiana, vaca pirenaica, vaca avileña, vaca retinta, vaca rubia "
    "gallega, vaca morucha, oveja latxa, oveja churra, oveja manchega, cabra malagueña, cabra murciana, cabra "
    "florida, cerdo celta, perro de agua español, mastín español, mastín del Pirineo, perdiguero de Burgos, alano "
    "español, podenco ibicenco, galgo español, gos d'atura, ratonero bodeguero",
 4: "musaraña de Cabrera, musgaño de Cabrera, desmán pirenaico, topo ibérico, liebre ibérica, liebre de piornal, "
    "liebre europea, ardilla moruna, ratón casero, topillo mediterráneo, topillo lusitano, murciélago enano, "
    "murciélago de borde claro, murciélago montañero, murciélago rabudo, murciélago de bosque, nóctulo gigante, "
    "nóctulo mediano, nóctulo pequeño, murciélago de Geoffroy, murciélago bigotudo, murciélago ratonero grande, "
    "rata almizclera, coipú, ciervo sika, arruí, muflón de Córcega, cabra asilvestrada, burro catalán, zampullín, "
    "somormujo lavanco, cormorán moñudo, morito común, garza real, tarro blanco, tarro canelo, ánsar común, cisne, "
    "silbón, ánade friso, cuchara, rabudo, cerceta común, porrón europeo, porrón moñudo, serreta, eider, negrón, "
    "havelda, pato malvasía, gaviota patiamarilla, gaviota sombría, gaviota reidora, gaviota cabecinegra, págalo, "
    "correlimos, archibebe, agachadiza, chocha perdiz=becada, zarapito, aguja colinegra, ostrero, vuelvepiedras, "
    "chorlitejo, canastera, torillo, guión de codornices, polluela, rascón, calamón común, focha común, "
    "gallineta=polla de agua, paloma torcaz, paloma bravía, tórtola, tórtola turca, cotorra argentina, cotorra de "
    "Kramer, bulbul, pájaro moscón, bigotudo, buscarla, carricero, ruiseñor bastardo, cistícola, zarcero, curruca "
    "rabilarga, curruca cabecinegra, curruca capirotada, papamoscas, reyezuelo, chochín, acentor alpino, gorrión "
    "alpino, gorrión moruno, gorrión chillón, gorrión molinero, pinzón azul, pinzón real, pardillo, lúgano, "
    "verderón serrano, picogordo, escribano montesino, triguero, escribano palustre, escribano soteño, escribano "
    "hortelano, camaleón, salamanquesa común, gecko, lagartija de Bocage, lagartija carpetana, lagartija serrana, "
    "lagartija pirenaica, lagarto atlántico, lagarto tizón, lisa, tortuga laúd, tortuga verde, sapo común, sapo "
    "partero ibérico, sapo partero bético, rana de San Antonio meridional, rana bermeja, rana pirenaica, salamandra "
    "común, tritón alpino, tritón palmeado, tritón pirenaico, tritón del Montseny, barbo comizo, barbo de Graells, "
    "barbo colirrojo, gobio, piscardo, madrilla, loina, bagre, lamprehuela, trucha común, trucha arcoíris, perca "
    "sol, alburno, gambusia, carpín, pez gato, lucioperca, náyade, mejillón cebra, almeja de río, cangrejo señal, "
    "cangrejo rojo americano, caracol, babosa",
 5: "",
},
"en_cabalgata": {
 1: "Reyes Magos=Reyes, Melchor, Gaspar, Baltasar, caramelos, carrozas=carroza, camellos=camello, niños, "
    "pajes=paje, regalos, música=banda de música, gente=público, caballos",
 2: "cartero real, estrella=estrella de Oriente, luces, farolillos, antorchas, bengalas, confeti, serpentinas, "
    "globos, burbujas, pompas de jabón, nieve artificial=nieve, fuegos artificiales, petardos, cohetes, tambores, "
    "trompetas, banda, charanga, batucada, bailarines, bailarinas, majorettes, malabaristas, zancudos, acróbatas, "
    "payasos, saltimbanquis, gigantes y cabezudos=gigantes=cabezudos, dragones, dinosaurios, muñecos, peluches, "
    "personajes de Disney, personajes de dibujos, superhéroes, princesas, Mickey, Minnie, pastores, ángeles, belén "
    "viviente, Virgen, San José, niño Jesús, ovejas, burro, buey, mula, elefante, dromedario, carbón=carbón dulce, "
    "cartas=cartas a los Reyes, buzón real, sacos, cofres, oro, incienso, mirra, coronas, capas, túnicas, barbas, "
    "pelucas, turbante, padres, abuelos, carritos de bebé, hombros=niños a hombros, escaleras, sillas, vallas, "
    "policía, guardia urbana, Protección Civil, ambulancia, voluntarios, alcalde, ayuntamiento, pancartas, "
    "paraguas=paraguas al revés, bolsas para caramelos=bolsas, golosinas, piruletas, chuches, chocolatinas, frío, abrigos, "
    "bufandas, gorros, roscón=roscón de Reyes, chocolate caliente, churros, castañas, vendedores ambulantes=vendedores, globos "
    "de helio, trompetillas, matasuegras, carros, tractores, camiones, plataformas, altavoces, focos",
 3: "heraldo, heraldos, embajador real, emisario, séquito, cortejo, comitiva, guardia real, soldados romanos, "
    "legionarios, beduinos, tuaregs, odaliscas, bailarinas árabes, danza del vientre, faquires, encantador de "
    "serpientes, magos, ilusionistas, lanzallamas, tragafuegos, escupefuegos, mazas de fuego, monociclo, "
    "patinadores, ciclistas, zancos, títeres, marionetas, pasacalles, comparsa, bastoneras, tamborileros, "
    "dulzaineros, gaiteros, txistularis, grallers, castellers, bandas de cornetas y tambores, coros, villancicos, "
    "hadas, estrella fugaz, cometa, luna, sol, nubes, planetas, globo aerostático, barco, nave espacial, castillo, "
    "palacio, pirámide, oasis, palmeras, desierto, tienda árabe, alfombra mágica, lámpara mágica, genio, Aladdín, "
    "jeque, sultán, pavo real, leones, tigres, osos, ponis, burros, llamas, ocas, caramelos de goma, caramelos sin "
    "azúcar, caramelos de café, caramelos de fresa, gominolas, balones, juguetes, pelotas, bolas de nieve, nieve de "
    "espuma, espuma, purpurina, pétalos, papelitos, baile, coreografía, desfile, recorrido, itinerario, plaza "
    "mayor, balcón del ayuntamiento, discurso, pregón, llaves de la ciudad, entrega de llaves, llegada en barco, "
    "llegada en helicóptero, puerto, carroza de Melchor, carroza de Gaspar, carroza de Baltasar, carroza de la "
    "estrella, carroza del cartero real, pancarta de bienvenida, cámara de televisión, retransmisión, fotógrafos, "
    "móviles, selfis, lluvia, viento, empujones, codazos, llantos, gritos, aplausos, ilusión, emoción, nervios",
 4: "palio, palanquín, sillas de manos, porteadores, abanicos de plumas, plumeros, estandartes, banderolas, "
    "gonfalones, pendones, heraldistas, timbaleros, añafiles, clarines, chirimías, cornamusas, bueyes, carretas, "
    "diligencia, coche de caballos, calesa, landó, berlina, carruaje, dromedarios, jirafas de cartón, elefantes de "
    "cartón, camellos de cartón piedra, cartón piedra, tracas, pirotecnia, humo de colores, láser, proyecciones, "
    "mapping, drones, pantalla gigante, escenario, megafonía, presentador, locutor, speaker, DJ, carbón de azúcar, "
    "mazapanes, turrón, polvorones, peladillas, almendras garrapiñadas, palomitas, algodón de azúcar, zanfona, "
    "pandereta, zambomba, castañuelas, chinchín, cascabeles, campanas, campanillas",
 5: "",
},
})

MANO.update({
"forma_cabeza": {
 1: "cabeza, coco, tarro, chola, melón, azotea, cráneo, mollera, sesera, cholla, testa, cocorota, calabaza",
 2: "cabezota, cabezón, cabecita, cholita, coquito, olla, cebolla, mente, seso=sesos, cerebro, pelota, bola, "
    "chirimoya, casco, materia gris, coronilla, nuca, cogote, chaveta, caletre, magín, entendederas, chirumen, "
    "meninges, buhardilla, testera, testuz, la cabeza, el coco, el tarro, la chola, el melón, la azotea, "
    "la sesera, la mollera, la cholla, el cráneo, la testa",
 3: "cacumen, morra, coca, chinostra, sabiola, cachola, calavera, cabeza de chorlito, cabeza hueca, "
    "cabeza loca, cabeza dura, cabeza cuadrada, bóveda craneal",
 4: "bocho, marote, zapallo, mate, bocha, tatema, totuma=tutuma, occipucio, sincipucio, calota",
 5: "",
},
"tiene_tornillos": {
 1: "mueble=muebles, silla=sillas, mesa=mesas, gafas, coche, bicicleta=bici, ordenador, móvil, armario, "
    "estantería=estanterías, cama, puerta, Frankenstein",
 2: "mueble de Ikea=Ikea, mesa de Ikea, estante, balda, cajonera, cajón=cajones, escritorio, sofá, litera, "
    "cuna, trona, carrito de bebé, patinete, patinete eléctrico, moto, motocicleta, avión, tren, barco, "
    "camión, autobús, tractor, rueda=ruedas, motor, bisagra=bisagras, pomo, manilla, picaporte, cerradura, "
    "enchufe, interruptor, lámpara, flexo, foco, ventilador, aire acondicionado, radiador, calefacción, "
    "lavadora, lavavajillas, nevera=frigorífico, microondas, horno, vitrocerámica, campana extractora, "
    "televisión=tele, portátil, tablet, consola, mando, teclado, ratón, impresora, altavoz, reloj, "
    "gafas de sol, juguetes, Meccano, robot, cuadro, espejo, perchero, colgador, soporte de tele, "
    "ventana, persiana, mampara, inodoro=váter, cisterna, grifo, ducha, "
    "barandilla, escalera, andamio, prótesis, implante dental=implantes=implante, placa de titanio, ortodoncia, "
    "monopatín=skate, patines, guitarra, piano, batería, lámpara de techo, tabla de planchar, buzón, valla, "
    "columpio, tobogán, máquina, alicates, tijeras, olla exprés=olla a presión, cafetera, cafetera italiana, "
    "batidora, tostadora, secador, plancha, maquinilla, robots, Robocop, Iron Man",
 3: "caja de luz, cuadro eléctrico, regleta, lámpara de pie, aplique, plafón, tapa del váter, bidé, lavabo, "
    "mueble de baño, toallero, portarrollos, barra de cortina, riel, estor, barra de armario, tirador=tiradores, "
    "guía de cajón=correderas, somier, cabecero, mesilla, cómoda, zapatero, vitrina, aparador, mueble de salón, "
    "mueble de tele, banco, taburete, silla de oficina, silla gaming, sillón, mecedora, tumbona, sombrilla, "
    "toldo, pérgola, caseta de jardín, cortacésped, motosierra, sierra de calar, radial, lijadora, "
    "atornillador, llave inglesa, gato hidráulico, banco de trabajo, tornillo de banco, sargento, torno, "
    "fresadora, maquinaria, culata, cárter, carburador, llanta, matrícula, parachoques, retrovisor, "
    "asiento del coche, silla de coche para niños, baca, portabicis, sillín, manillar, pedales, frenos, "
    "guardabarros, cesta de bici, timbre de bici, cuadro de bici, maqueta, muñeco articulado, mando a distancia, "
    "tapa de las pilas, smartphone, iPhone, disco duro, placa base, torre del ordenador, servidor, "
    "antena parabólica, antena, soporte de monitor, monitor, proyector, pizarra, pupitre, canasta, portería, "
    "farola, semáforo, señal de tráfico, marquesina, banco del parque, papelera, reja, verja, portón, "
    "puerta de garaje, cancela, aldaba, mirilla, cerrojo, caja fuerte, taquilla, máquina de café, "
    "máquina expendedora, cajero automático, ascensor, escalera mecánica, puente, torre Eiffel, noria, "
    "montaña rusa, atracción de feria, aerogenerador, placa solar, grúa, excavadora, hormigonera, "
    "satélite, cohete, submarino, hélice, mástil, timón",
 4: "prótesis de cadera, prótesis de rodilla, clavo intramedular, fijador externo, tornillo pedicular, "
    "artrodesis, osteosíntesis, implante de titanio, montura, patillas de gafas, bisagra de gafas, "
    "microscopio, telescopio, prismáticos, trípode, cámara de fotos, objetivo, reloj de pulsera, reloj de "
    "pared, reloj de cuco, caja de música, gramófono, tocadiscos, radio, walkie-talkie, máquina de coser, "
    "máquina de escribir, calculadora, sacapuntas de manivela, molinillo de café, picadora, robot de cocina, "
    "Thermomix, licuadora, exprimidor, freidora, freidora de aire, sandwichera, gofrera, barbacoa, estufa, "
    "caldera, termo, calentador, bomba de agua, depuradora, aspiradora, robot aspirador=Roomba, tendedero, "
    "secadora, cortapelos, plancha del pelo, báscula, silla de ruedas, andador, muletas=muleta, camilla, "
    "cama de hospital, sillón de dentista, carro de la compra, carro del súper, maleta, trolley, silla de paseo, "
    "cambiador, puerta de seguridad, bombín, escopeta, rifle, pistola, mira telescópica, ballesta, "
    "guitarra eléctrica, clavijero, puente de guitarra, platillos, pie de micro, atril, amplificador, mesa de "
    "mezclas, mosquitera, contraventana, puerta corredera, puerta blindada, marco de puerta, rodapié, "
    "encimera, fregadero, raíl=carril, vía del tren, estructura metálica, viga, torre eléctrica, poste de luz, "
    "Scalextric, coche teledirigido, dron, patín, tabla de snowboard, fijaciones de esquí, esquís, casco de moto",
 5: "",
},
"cancion_julio": {
 1: "Me olvidé de vivir, Soy un truhán soy un señor=Soy un truhán=Un truhán, La vida sigue igual, Hey=Hey!, "
    "Abrázame, Gwendolyne=Gwendoline, Manuela, Lo mejor de tu vida, Por el amor de una mujer, De niña a mujer, "
    "Bamboleo=Bambolea, Volver a empezar=Begin the Beguine, Pobre diablo, 33 años=Treinta y tres años",
 2: "Un canto a Galicia, Quijote, Momentos, Vous les femmes, Hombre solitario, Candilejas, "
    "Caruso, La gota fría, Agua dulce agua sal, Nathalie=Natalie, Isla en el sol, Esa mujer, Amantes, "
    "Me va me va=Me va, Quiero, Lía, Júrame, To All the Girls I've Loved Before=To all the girls, My Love, "
    "Ae Ao, Crazy, Derroche, El amor, Cuando vuelva a amanecer, Ni te tengo ni te olvido, La paloma, "
    "Si el amor llama a tu puerta, Mamy Blue, Pensami, Cucurrucucú paloma, Bésame mucho, Guantanamera, "
    "La carretera, Yo canto, Río rebelde, Pájaro chogüí, Fallaste corazón, Solamente una vez, La mer, "
    "All of You, Moonlight Lady, Todo el amor que te hace falta, Así nacemos, A veces tú a veces yo, "
    "Un día tú un día yo, La nave del olvido, Quizás quizás quizás, Morriñas, Abril en Portugal, Minueto",
 3: "El día que me quieras, A media luz, Caminito, Volver, La cumparsita, Mi Buenos Aires querido, "
    "Adiós pampa mía, Je n'ai pas changé, Il faut toujours un perdant, Viens m'embrasser, Que nadie sepa mi "
    "sufrir, Como el álamo al camino, Cantándole al mar, Alma llanera, Se mi lasci non vale, Starry Night, "
    "Can't Help Falling in Love, Let It Be Me, I Know It's Over, "
    "Sono un pirata sono un signore",
 4: "",
 5: "",
},
"personaje_picapiedra": {
 1: "Pedro Picapiedra=Pedro=Fred=Fred Flintstone, Vilma Picapiedra=Vilma=Wilma=Wilma Flintstone, "
    "Pablo Mármol=Pablo=Barney=Barney Rubble, Betty Mármol=Betty=Betty Rubble, "
    "Pebbles=Pebbles Picapiedra=Pebbles Flintstone, Bam-Bam=Bam Bam=Bambam=Bamm-Bamm=Bam-Bam Mármol, Dino",
 2: "Señor Rajuela=Sr. Rajuela=Rajuela=Mr. Slate, Gazú=Gazoo=el Gran Gazú=Gazu=The Great Gazoo, Hoppy, "
    "Baby Puss=el gato=el gato dientes de sable=gato dientes de sable, Pearl Slaghoople=la suegra de Pedro=suegra, "
    "los Picapiedra=Picapiedra=familia Picapiedra, los Mármol=Mármol=familia Mármol, Joe Rockhead, "
    "Arnold=Arnold el repartidor, Tex Hardrock, Ann-Margrock, Stony Curtis, Gran Búfalo",
 3: "Ed Flintstone, Edna Flintstone, Schleprock, Moonrock, Penny Pillsbury, Chip Rubble=Chip, Roxy Rubble=Roxy, "
    "Cavey Jr., Capitán Cavernícola=Captain Caveman, Frankenstone=los Frankenstone, Búfalos Mojados=Logia del Búfalo",
 4: "",
 5: "",
},
"ciudad_grecia": {
 1: "Atenas, Tesalónica=Salónica=Thessaloniki, Esparta=Sparti, Corinto, Olimpia, Delfos, Rodas, Heraclión=Heraklion",
 2: "Patras, Larisa=Larissa, Volos, Ioánina=Ioannina, La Canea=Chania=Janiá, Corfú=Kerkyra=Corfu, Kavala, "
    "Kalamata, Micenas, Nauplia=Nafplio, Argos, Trípoli=Tripolis, El Pireo=Pireo=Piraeus, Mykonos=Míkonos=Miconos, "
    "Santorini=Santorín=Fira=Thira, Naxos, Paros, Rétino=Rethymno=Réthimno, Mitilene=Mytilene, Kos=Cos, "
    "Zante=Zakynthos=Zacinto, Argostoli, Cefalonia, Lefkada=Léucade, Ítaca, Hidra, Egina, Tebas=Thiva, "
    "Maratón=Marathonas, Eleusis=Elefsina, Lamia, Calcis=Chalkida, Alejandrópolis=Alexandroupoli, Kalambaka, "
    "Meteora, Esciatos=Skiathos, Agios Nikolaos, Ermúpoli=Hermúpolis=Ermoupoli, Siros, Samos, Quíos=Chios",
 3: "Kozani, Serres, Drama, Xanthi=Janti, Komotini, Veria=Berea, Edessa, Florina, Kastoria, Katerini, Trikala, "
    "Karditsa, Préveza, Arta, Igumenitsa=Igoumenitsa, Agrinio, Mesolongi=Missolonghi, Pirgos, Egio=Aigio, "
    "Livadia, Sitia, Ierapetra, Glyfada, Marusi=Amarousio, Peristeri, Kalithea, Nea Smirni, Megara, Spetses, "
    "Monemvasia, Mistrás=Mistra, Naupacto=Lepanto=Nafpaktos, Pela, Vergina, Dion, Filipos, Estagira, "
    "Kilkís, Polígiros, Grevená, Amfisa, Karpenisi, Kiato, Loutraki, Gythio, Areópolis, Pilos, "
    "Metoni, Koroni, Kyparissia, Tolo, Epidauro, Hersonissos, Malia, Elounda, Anógia, Gortina, Festos, "
    "Cnosos=Knossos, Lindos, Faliraki, Patmos, Leros, Kalymnos, Symi, Karpathos, Milos, Sifnos, Folegandros, "
    "Tinos, Andros, Kea, Skopelos, Alonissos, Skyros, Limnos, Thasos, Samotracia, Lesbos, Ikaria, Kithira, "
    "Parga, Sivota, Metsovo, Kastraki, Oia, Parikia",
 4: "Acarnas, Ilio, Egaleo, Zografos, Vyronas, Nea Ionia, Halandri, Kifisia, Vouliagmeni, Varkiza, Lavrio, "
    "Rafina, Salamina, Perama, Keratsini, Nikaia, Korydallos, Kalamaria, Evosmos, Neapoli, "
    "Pylaia, Sindos, Giannitsa, Naousa, Ptolemaida, Siatista, Elassona, Farsala, Almyros, Domokos, Atalanti, "
    "Karystos, Istiea, Edipsos, Amaliada, Filiatra, Megalopoli, Kranidi, "
    "Ermioni, Porto Heli, Leonidio, Molaoi, Orestiada, Didymoteicho, Soufli, Sapes, "
    "Nea Moudania, Arnea, Ierissos, Ouranoupoli, Kassandra, Sithonia, Tirnavos, Mouzaki, Konitsa, "
    "Filiates, Paramythia, Astakos, Vonitsa, Amfilochia, Thermo, Lixouri, Vathy, Poros, "
    "Adamas, Kamari, Perissa, Imerovigli, Mirina, Plomari, Karlovasi, Pythagorio, Archangelos, Xilokastro, Nemea",
 5: "",
},
"animal_sudamerica": {
 1: "llama=llamas, alpaca=alpacas, jaguar, cóndor=cóndor de los Andes=cóndor andino, tucán, perezoso=oso perezoso, "
    "piraña=pirañas, anaconda, capibara=carpincho=chigüiro, armadillo=tatú, oso hormiguero, guacamayo=guacamayos, loro=loros, mono=monos",
 2: "guanaco, vicuña, ñandú, tapir=danta, coatí, mono aullador, tití, mono araña, mono capuchino, caimán, yacaré, "
    "delfín rosado=boto=delfín del Amazonas, pecarí, puma, ocelote, margay, oso de anteojos=oso andino, chinchilla, "
    "cobaya=cuy=conejillo de Indias, vizcacha, mara, agutí, paca, tortuga gigante=tortuga de Galápagos, iguana, "
    "iguana marina, pingüino de Magallanes, pingüino de Humboldt, lobo marino, león marino, elefante marino, "
    "colibrí=picaflor, flamenco, flamenco andino, rana venenosa=rana dardo, boa, boa constrictora, serpiente coral, "
    "tarántula, mariposa morfo, lobo de crin=aguará guazú, zorro andino=zorro culpeo, huemul, pudú, "
    "manatí, nutria gigante=lobo de río, arpía=águila arpía, hoatzín, piquero de patas azules, ibis escarlata, "
    "espátula rosada, pirarucú=paiche, anguila eléctrica, jabirú, caracara=carancho, gallito de las rocas=gallito de roca, "
    "cotorra argentina=cotorra monje=cotorra, hornero, cocodrilo del Orinoco, cocodrilo=cocodrilo americano, zorro, tortuga matamata=matamata",
 3: "tamarino león dorado=tití león dorado, tamarino, mono ardilla=saimirí, mono lanudo, uacarí, saki, mono nocturno, "
    "kinkajú=kinkajou, olingo, hurón menor, grisón, tayra, yaguarundí, gato andino, gato de Geoffroy, huiña=kodkod, "
    "ciervo de los pantanos, venado de las pampas, corzuela, pecarí de collar, pecarí labiado, tapir amazónico, "
    "tapir andino, coipo, tuco-tuco, mara patagónica, degú, cuis, zarigüeya, comadreja overa, yapok, "
    "monito del monte, murciélago vampiro=vampiro, tamandúa, armadillo gigante, pichiciego, mulita, peludo, "
    "quirquincho, tatú carreta, perezoso de dos dedos, perezoso de tres dedos, tonina, ballena franca austral, "
    "pingüino de Galápagos, cormorán de Galápagos, pinzones de Darwin, charapa, galápago, caimán negro, "
    "caimán de anteojos, anaconda verde, anaconda amarilla, boa esmeralda, serpiente de cascabel=cascabel, "
    "yarará, surucucú, mapanare, lagarto overo=tegú, basilisco, rana de cristal, sapo de caña, sapo de Surinam, "
    "rana del Titicaca, tetra neón, pez disco, escalar, oscar, arawana, dorado, surubí, pacú, tambaquí, "
    "raya de agua dulce, candirú, hormiga bala, hormiga cortadora, escarabajo Hércules, tarántula Goliat, "
    "araña errante, guacamayo azul=guacamayo jacinto, guacamayo rojo=guacamayo escarlata, guacamayo militar, "
    "loro amazónico=amazona, aratinga, tucán toco, tucancillo, arasarí, buitre rey, zopilote, águila coronada, "
    "lechucita vizcachera, guácharo, trogón, flamenco chileno, flamenco de James, ñandú petiso=choique, "
    "tinamú, pava de monte, paujil, chajá, cisne de cuello negro, coscoroba, cauquén, benteveo, tero, "
    "pato de torrente, cardenal",
 4: "taruca, zorro gris, zorro de Darwin, zorro chilla, zorro cangrejero, zorro de Sechura, perro de monte=perro "
    "vinagre, lobo de las Malvinas, gato de las pampas=gato colocolo, yaguareté, oso frontino, coatí andino, "
    "mapache cangrejero, hurón mayor, huillín, chungungo, lobo fino, foca leopardo, delfín austral, "
    "franciscana=delfín del Plata, tucuxi, manatí del Amazonas, sachavaca, coendú, chinchilla de cola corta, "
    "chinchilla de cola larga, ratón chinchilla, cururo, cuica, vampiro de alas blancas, mono aullador rojo, "
    "mono aullador negro, muriqui, mono choro, mono tocón, tití pigmeo, mono de Goeldi, maquisapa, "
    "pingüino de penacho amarillo, petrel, fragata, pelícano peruano, guanay, parina grande, parina chica, "
    "pájaro campana, saltarín, tangara, chalchalero, ñacurutú, urutaú, picaflor gigante, colibrí de Juan "
    "Fernández, loro tricahue, choroy, cachaña, ñanday, tucán andino, motmot=momoto, jacamar, hocó, tuyuyú, "
    "macá tobiano, pato vapor, rana de Darwin, sapo partero",
 5: "",
},
"en_nochevieja": {
 1: "uvas=las doce uvas=12 uvas=doce uvas, campanadas=las campanadas=doce campanadas, cava=champán=champagne, "
    "Puerta del Sol=Sol=reloj de la Puerta del Sol, reloj, fiesta, cena, fuegos artificiales, cotillón, confeti, "
    "brindis, matasuegras, ropa interior roja=bragas rojas=calzoncillos rojos",
 2: "Cristina Pedroche=Pedroche, Anne Igartiburu=Igartiburu, Ramón García=Ramontxu, Chicote=Alberto Chicote, "
    "vestido de Pedroche, televisión=la tele=tele, La 1, Antena 3, gala de Nochevieja, cuartos=los cuartos, "
    "carillón, la bola, Año Nuevo=año nuevo, propósitos=propósitos de año nuevo, deseos, besos, abrazos, "
    "familia, amigos, gorros=gorritos=gorros de fiesta, serpentinas, globos, trompetillas, pitos, collares hawaianos, "
    "gafas con el año, purpurina, lentejuelas, vestido de fiesta=vestido, alcohol, bebida=bebidas, traje, pajarita, tacones, maquillaje, copas, "
    "copas de cava, anillo en la copa=anillo dentro de la copa, oro en la copa, langostinos, gambas, marisco, "
    "cordero, pavo, jamón, canapés, turrón, polvorones, mazapán, bombones, bolsa de cotillón, "
    "uvas peladas=uvas sin pepitas, uvas en lata=uvas de la suerte, baile, música, DJ, discoteca, karaoke, "
    "resaca, calle, petardos, frío, abrigo, taxi, colas, entradas, barra libre, chocolate con churros=churros, "
    "borrachos, botellón, cuenta atrás, año viejo, 31 de diciembre, medianoche=doce de la noche, "
    "mensajes=felicitaciones=WhatsApp, videollamadas, llamadas, fotos, selfis, stories",
 3: "Casa de Correos, bola dorada, preúvas=pre-uvas=ensayo de las campanadas, Mecano, Un año más, Martes y Trece=Martes y 13, "
    "José Mota=especial de José Mota, Cruz y Raya, discurso del Rey=mensaje del Rey, Encarna de Noche, Telecinco, "
    "Cuatro, laSexta, TV3, Canal Sur, Telemadrid, capa de Ramón García, Lalachus, David Broncano=Broncano, "
    "Marisa Naranjo, Mama Chicho, lentejas, vino, sidra, cerveza, gin-tonic, cubata, chupitos, licor, Moët, "
    "Freixenet, Codorníu, anuncio de Freixenet, burbujas, corcho, descorchar el cava, mantel, decoración, "
    "guirnaldas, luces, velas, bengalas, cohetes, tracas, perros con miedo, ruido, Nueva York, Times Square, "
    "bola de Times Square, Londres, Big Ben, Río de Janeiro, Copacabana, Sídney=Sydney, Ópera de Sídney, "
    "Kiribati, Nueva Zelanda, juegos de mesa, cartas, bingo, zapatos en la mano, ventanas abiertas, "
    "dar una vuelta con la maleta=maleta, entrar con el pie derecho=pie derecho, billete en el zapato=dinero en el zapato, "
    "comer las uvas debajo de la mesa, lista de propósitos, gimnasio, dieta, dejar de fumar, aprender inglés, "
    "calendario nuevo, agenda nueva, atragantarse con las uvas=atragantarse, pepitas, pelar uvas, "
    "uvas de gominola, primer beso del año, fiesta en casa, fiesta en un hotel, bares, metro toda la noche, "
    "San Silvestre=San Silvestre Vallecana, disfraces, esmoquin, roscón",
 4: "carillón de Losada=reloj de Losada, Losada, confundirse con los cuartos, Hogmanay, Auld Lang Syne, "
    "Réveillon, Silvester, Saint-Sylvestre, Ōmisoka, año viejo quemado=muñeco del año viejo=quemar el año viejo, "
    "saltar las olas=siete olas, ropa blanca, monedas, espigas de trigo, barrer la casa, tirar agua por la ventana, "
    "romper platos, cava brut nature, champán rosado, pendiente de oro",
 5: "",
},
})
