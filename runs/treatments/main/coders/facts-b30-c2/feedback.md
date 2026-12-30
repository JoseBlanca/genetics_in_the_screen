# Feedback, facts-b30-c2

- **Murder by prescription (tt1307410).** `treatment_acts` was empty, but "what whoever gives it presents as a treatment is one" seems to cover a poison given as a prescription, so I added it. `other_end` has no value for killing (I used `abuse`), and `harm_from` does not say whether a deadly dose given on purpose is `carer` or `both`.
- **A cure that comes undone (tt0101368, tt0928177).** A regrown arm that turns into a creature and leaves, and a tumour that grows back: I coded a benefit that is lost later. The sheet could say when a relapse is `lost_later` and when it is `benefit` = `no`, and when a remedy that goes wrong is harm rather than loss of the benefit.
- **Declared cured, but in mockery (tt0910555).** The patient says she is well in a scene the story mocks; I used `not_told`.
- **A sane person treated (tt0094910, Baird).** Nothing to treat: `benefit` `no` or `not_told`? Is wrongful confinement with drugs notable harm in life when no damage is told?
- **Impostor carers (tt0094910).** `care` depends on who gives it, so talk by a false psychiatrist fits two values. I took lying about who he is as a `breach`.
- **Paying with sex (tt0062249).** Carla "trades herself" for the morphine at the seller's price. It is not clear whether agreeing under that pressure is `given`, `taken` or `unclear`.
- **Tests made after the treatment (tt0101368).** Eve's finger is cut off to test the same formula, but after both treatments; I charged it to neither.
- **Animals in tests (tt0101368).** One line spoken to an animal hardly settles whether the story treats it as somebody.
- **Care withheld (tt0062249).** Blocking the operation leads to the death, but `stopped` gives `harm` = `not_shown`, so the weight of the denial is lost.
