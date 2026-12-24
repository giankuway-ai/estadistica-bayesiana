# Cómo leer este repositorio

Qué significa cada nombre, código, símbolo y color. Cada uno quiere decir **una sola cosa** en todo el repositorio.

[Tipos de material](#tipos-de-material) · [Códigos](#códigos) · [Símbolos del mapa](#símbolos-del-mapa) · [Papers](#papers) · [Colores](#colores) · [En las soluciones](#en-las-soluciones)

## Tipos de material

| Nombre | Qué es | Del profesor |
|---|---|---|
| **Teoría, Práctica, Script** | sus diapositivas, hojas de ejercicios y código en R | sí, sin cambios |
| **Apuntes revisados** | teoría y ejemplos de clase, corregidos y recalculados | se basan en sus clases |
| **Práctica resuelta** | todas las preguntas, paso a paso | resuelve sus hojas |
| **Teoría complementaria** | cómo se conecta el capítulo, tablas y demostraciones | no |
| **Material extra** | todo lo que va más allá del curso; son los cuatro de abajo | no |
| · [Ejercicios de libros](../../README.md#ejercicios-de-libros) | 182 ejercicios de Gelman y Lee, un HTML por capítulo | no |
| · [Temas extra](../mas-alla/README.md#lo-que-ya-puedes-leer) | un tema nuevo completo: MCMC, JAGS | no |
| · [Casos en R](../mas-alla/README.md#lo-que-ya-puedes-leer) | situaciones resueltas en R: diseño, A/B, machine learning, series | no |
| · Papers: [IA](../mas-alla/bayes-e-ia.md) y [experimentos](../mas-alla/bayes-experimentos-no-parametrica.md) | lo que se investiga hoy, resumido | no |

## Códigos

| Código | Qué es | Ejemplo |
|---|---|---|
| **número y letra** | un tema **ya visto** en el curso | 2f: capítulo 2, sexto tema (Jeffreys) |
| **número y número** | un tema **para seguir**, más allá del sílabo | 6.2: bloque 6, segundo tema (MCMC) |
| **← 2f** | de qué tema del curso sale esa rama | |
| **Ejemplo 25** | el de las diapositivas del profesor | |

Los bloques 1 a 6 son los capítulos del curso. Los demás son áreas: 7, machine learning; 8, diseños experimentales; 9, no paramétrica; 10, series de tiempo; 11, más lejos del curso.

Junto a un libro, el número es **de ese libro**: «Gelman, 11.4, p. 281» es su apartado 11.4.

## Símbolos del mapa

| En la lista | En el gráfico | Qué significa |
|---|---|---|
| **código 2f** | placa cuadrada | ya visto con el profesor |
| 📗 | círculo relleno | ya tiene material aquí |
| sin símbolo | círculo vacío | por ahora, solo la pregunta y el libro |
| Ⓜ️ | M blanca | suele necesitar MCMC: simular la posterior cuando no tiene fórmula conocida |
| ⚪ | círculo punteado | método clásico, sin priori, para comparar |

**Para practicar al terminar:** una idea para que la hagas tú. No tiene solución aquí.

## Papers

| Marca | Qué significa |
|---|---|
| ◆ | mejora la propia estadística bayesiana |
| ◇ | de apoyo: no propone un método bayesiano |
| sin marca | usa estadística bayesiana que ya existía |
| recuadro punteado | lo que sus autores creen o proponen, no un resultado |
| *preprint* | no encontramos una versión revisada por pares |

## Colores

En las soluciones, las animaciones y los diagramas de los capítulos, el color es la **etapa** del profesor:

| Color | Etapa |
|---|---|
| 🔵 azul | fundamental; en las animaciones, también los datos |
| turquesa | verosimilitud |
| 🟠 naranja | a priori |
| 🟢 verde | posterior |
| 🟣 morado | predictiva |

En el mapa, los papers y «Cómo se construyó», los colores solo separan bloques: no son etapas.

## En las soluciones

| Marca | Qué significa |
|---|---|
| 📖 | de qué libro sale el ejercicio, con número y página |
| 💡 | pistas, para intentarlo antes de ver la solución |
| 📝 | nota añadida al revisar |
| ⚠️ | cuidado: un error frecuente, o algo que no coincide con la hoja o el libro |
| ✅ y ❌ | la respuesta de la foto o del cálculo está bien, o mal |
| «No está en las diapositivas: se deduce» | no lo puedes dar por sabido en el examen |
| **(añadido)** | no viene en el enunciado original |
| `# cambia:` | la línea que difiere del código del profesor |
| `#>` | lo que responde R o Python |
| 🐍 | «Ver en Python»: lo mismo que el código en R de arriba. «Comprobar en Python»: en una demostración, el resultado se recalcula por otro camino. Es un añadido: el profesor enseña R. Si hay simulación, sale parecido, no igual |

Notación: $\underline{y}$ es la muestra completa, $\tilde{y}$ una observación nueva y $\propto$ «proporcional a».
