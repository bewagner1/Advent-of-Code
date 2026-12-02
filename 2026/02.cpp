/**
 * Solution to the 2026/12/02 Advent of Code puzzle
 */

#include <fstream>
#include <iostream>
#include <unordered_map>

int main(int argc, char *argv[]) {
  if (argc != 2) {
    std::cerr << "Usage: ./02 <path/to/puzzle>" << std::endl;
    return 1;
  }

  std::ifstream puzzle(argv[1]);
  if (!puzzle.is_open()) {
    std::cerr << "ERROR: Unable to open puzzle \"" << argv[1] << '\"'
              << std::endl;
    return 1;
  }

  const std::unordered_map<char, std::unordered_map<char, unsigned long>> map =
      {{'r', {{'r', 6}, {'o', 1}, {'y', 2}, {'g', 3}, {'b', 4}, {'v', 5}}},
       {'o', {{'r', 5}, {'o', 6}, {'y', 1}, {'g', 2}, {'b', 3}, {'v', 4}}},
       {'y', {{'r', 4}, {'o', 5}, {'y', 6}, {'g', 1}, {'b', 2}, {'v', 3}}},
       {'g', {{'r', 3}, {'o', 4}, {'y', 5}, {'g', 6}, {'b', 1}, {'v', 2}}},
       {'b', {{'r', 2}, {'o', 3}, {'y', 4}, {'g', 5}, {'b', 6}, {'v', 1}}},
       {'v', {{'r', 1}, {'o', 2}, {'y', 3}, {'g', 4}, {'b', 5}, {'v', 6}}}};

  unsigned long part_one = 0;
  char curr = 'r', instruction;
  while (puzzle >> instruction) {
    part_one += map.at(curr).at(instruction);
    curr = instruction;
  }
  puzzle.close();

  std::cout << "The robot travels a total distance of " << part_one
            << std::endl;

  return 0;
}
