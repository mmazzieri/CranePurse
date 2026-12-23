//! What the bridge itself says, in the language the app chose; the engine translates its own words.

use cashcraft_engine::i18n::{Lang, lang};

pub fn no_file() -> &'static str {
    pick("there is no data file on the phone", "sul telefono non c'è nessun archivio")
}

pub fn in_use() -> &'static str {
    pick("the data file is in use", "l'archivio è in uso")
}

pub fn not_a_data_file() -> &'static str {
    pick("the file is not a CashCraft data file", "il file non è un archivio di CashCraft")
}

pub fn damaged() -> &'static str {
    pick("the data file is damaged or not all here yet", "l'archivio è danneggiato o non è ancora tutto qui")
}

pub fn there_already() -> &'static str {
    pick("the file is there already", "il file c'è già")
}

pub fn unreadable_statement() -> &'static str {
    pick("the statement could not be read", "l'estratto conto non si può leggere")
}

pub fn unknown_operation(name: &str) -> String {
    format!("{} \"{name}\"", pick("unknown operation", "operazione sconosciuta"))
}

fn pick(english: &'static str, italian: &'static str) -> &'static str {
    match lang() {
        Lang::En => english,
        Lang::It => italian,
    }
}
