from functions.get_files_info import get_files_info, print_list_of_files

print(print_list_of_files("calculator", "."))
print(print_list_of_files("calculator", "pkg"))
print(print_list_of_files("calculator", "/bin"))
print(print_list_of_files("calculator", "../"))