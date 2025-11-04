from collections import UserDict
from utils import get_upcoming_birthdays

class AddressBook(UserDict):

  def add_record(self, record):
    if record.name.value in self.data:
      print(f'Такий контакт вже існує')
      return False

    else:
      self.data[record.name.value] = record
      return True

  def find(self, name):
    record = self.data.get(name)
    if record is None:
      print(f'Запису {name} не знайдено')

    return record

  def delete(self, name):
    if self.data.pop(name, None):
      print(f'Контакт {name} видалено.')
      return True

    print(f'Контакт {name} не знайдено.')
    return False
  
  def get_upcoming_birthdays(self):
    contacts = []
    for contact in self.data.values():
      if not (contact.birthday and contact.birthday.value):
        continue

      contacts.append({
        'name': contact.name.value,
        'phones': [p.value for p in contact.phones],
        'birthday': contact.birthday.value.strftime("%Y.%m.%d")
      })
    return get_upcoming_birthdays(contacts)