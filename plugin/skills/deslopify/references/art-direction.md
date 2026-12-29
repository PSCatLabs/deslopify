# Finding the idea, and setting it well

## Where ideas come from

Go through the facts and ask, in this order:

1. **Count.** How many things are on the list? Four fillings, four panes, ten stamps,
   eighteen hours. A number is a shape waiting to be drawn.
2. **The name.** Is there a picture in it that can *do a job*? A lantern can hold a menu.
   A dove on top of the name does nothing.
3. **The claim nobody else can make.** Eighteen hours of broth. Since 1994. Two sons.
4. **The shape of the product.** A taco is a half-disc. So is a margarita glass, upside down.
5. **The trade's own graphics.** Barber poles, sign-painters' alphabets, porcelain, papel
   picado, butcher paper, transit maps. Use them the way the trade does, at full size.

Then the test: cover the name. Could the shop next door use it?

An idea can also be purely typographic: the longest word run off the edge (mark that fact `"bleeds": true`), one price
filling the sheet. "Tasteful type on a nice colour" is not an idea.

Four that worked, in `examples/` of the repository:

| Business | Idea | Lead face | Ground |
|---|---|---|---|
| Taqueria | Four fillings are the four layers of one taco | AvantGarde-Demi | Mexican pink |
| Pho house | A porcelain bowl; 18 hours of broth, 18 rings | Palatino | Porcelain white |
| Coffee shop | The lantern's panes are the menu; ten cups, the tenth lit | Bookman-Demi | Bottle green |
| Barbers | "& Sons": one tall pole, two short ones | NewCenturySchlbk | Warm stock |

Do not reuse them. They belong to those shops.

## Order

Write down what is read first, second and third. First is the picture or the offer, and it
should be at least twice the size of second. Everything else is quiet, and lines up.

## Type (the built-in faces)

The names must be exact: a name pscat does not know is set in Helvetica.

| Face | Voice | Good for |
|---|---|---|
| AvantGarde-Demi, -Book, and -Oblique of each | Round, geometric, 1970 | Bold flat graphics, short words |
| Bookman-Demi, -Light, and Italic of each | Soft, warm, wide | Cafes, bakeries, anything friendly |
| Palatino-Bold, -Roman, -Italic, -BoldItalic | Written with a pen; full accents | Menus, restaurants with some calm |
| NewCenturySchlbk-Bold, -Roman, -Italic, -BoldItalic | Sturdy, plain-spoken | Trades, price lists, long-standing shops |
| Helvetica-Narrow-Bold | A shout in a small space | Sales, hours, hardware, auto |
| Times-Bold, -Roman, -Italic, -BoldItalic | Newspaper | Notices; dull at poster size |
| ZapfChancery-MediumItalic | Wedding invitation | Almost never |

One family is usually enough: a bold, a regular, an italic. Prices in the bold.
Everything of one rank is one size. Do not let `fitsay` size a list by word length: a kids'
cut is not twice as important as a shave.

## Colour

Two or three colours and one accent that appears once or twice and means something (the
free cup is the only orange thing on the page). Get the ground from the business. Check
the pairs: marigold on pink looks wonderful and measures 2.7:1.

## Space and edges

- One margin, about 7% of the width. Hang everything on it, and use `sayi` so that the
  ink of big and small letters lines up, not their boxes.
- A shape either clears the trim by the margin or bleeds well past it. Eight points short
  of the edge looks like a cutting mistake, and after cutting it will be one.
- Gaps between equal things are equal. Measure from the letters, not the baselines.
- Leave one large area empty.

## Drawing

Flat, few points, one line weight. Look at each drawn thing alone and ask what a stranger
would call it. Beef drawn as smooth ovals is kidney beans; a wide lantern is a house; a
wing in the wrong place turns a dove into a duck. If a drawing takes more than two tries,
choose a simpler thing to draw.

## The habit to watch for

Whoever makes several of these will repeat themselves: picture on top, wide headline
under it, address in the bottom corners. Before the critics see a set, put it side by side
and change the structure of any two that match.
