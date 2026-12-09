# Daily C++ Challenge

* This project is for me to practice C++. In this project there is a reset.bat to delete contents of target `h` and `cpp` files. For example `reset vector` deletes contents of `vector.h` and `vector.cpp` so that I can rewrite from scratch and run unittests. One can [diff the master and the dev branches on GitHub](https://github.com/ScottChiuNYC/dcc/compare/master..dev) 

![2026 Yearly Heatmap](yearly_heatmaps/2026.png?ts=10022025)
![2025 Yearly Heatmap](yearly_heatmaps/2025.png?ts=10022025)


Reset practice files with `reset.bat vector` (paired header/source) or `reset.bat visitor` (one `scratch/visitor.cpp` file). On Linux, use `./reset.sh visitor`. `reset all` intentionally only includes paired `cpp/` exercises, not `scratch/`. Reset empties file contents but does not delete the files. Committed versions can be restored from Git.

## Recording paper C++ practice

Use [practice-log.md](practice-log.md) for days when you study C++ without editing source files (for example, writing a design pattern on paper). Add a dated entry and commit it to `master`; no placeholder README edits are needed.

**GitHub Actions is the only writer of `yearly_heatmaps/*.png`.** The [Update C++ Practice Heatmap workflow](.github/workflows/update-heatmap.yml) runs after pushes to `master`, calls the pinned `daily_challenge` generator, and commits changed heatmap images. The old local `daily_challenge` pre-commit hook has been disabled to prevent binary merge conflicts. The workflow uses the America/New_York calendar and does **not** run the Windows/Linux build/test CI. Only entries representing actual practice should be added.

Use `cnp.bat` (Windows) or `./cnp.sh` (Linux) for a one-command commit and push. It stages source changes (including new and deleted files), resets only locally generated heatmap PNG differences, commits with the current Git timestamp, fetches and rebases onto the upstream with `--committer-date-is-author-date` (to preserve historical practice dates), then pushes. It stops if a merge is already in progress or Git reports a conflict; inspect `git status` before retrying.

## Current Copier-managed build workflow

DCC was adopted in place from https://github.com/ScottChiuNYC/copier-pypackage-cpp . The original git history, dev branch, daily challenge hook, heatmaps, and exercise sources were retained.

Run: python scripts/bootstrap.py, then python scripts/validate.py --wheel.
On Windows start open_vscode.bat, select Run current C++ file, and press F5. This scratch build does not invoke CMake. Automatic CMake configure is disabled and vcpkg parallelism is limited to 2.

After committing project changes, update the template with:
    copier update -a .copier-answers.pypackage-cpp.yml

Local commits no longer generate the heatmap; the GitHub Actions workflow owns it after pushes to `master`.
The vcpkg section below describes the previous/manual setup.

## vcpkg + GoogleTest

### Quick Setup (Automated Scripts)

**For Linux:**
```bash
./setup-vcpkg.sh
source ~/.bashrc  # Apply environment changes
```

**For Windows:**
```cmd
setup-vcpkg.bat
```

The scripts will automatically:
- Clone vcpkg
- Bootstrap vcpkg
- Set up the VCPKG_ROOT environment variable
- Initialize vcpkg for the project

### Windows Setup (Manual)
* [One time initial vcpkg setup](https://learn.microsoft.com/en-us/vcpkg/get_started/get-started?pivots=shell-cmd)
    * `git clone https://github.com/microsoft/vcpkg.git`
    * `cd vcpkg && bootstrap-vcpkg.bat`
    * `set "VCPKG_ROOT=C:\path\to\vcpkg"`
    * `set PATH=%VCPKG_ROOT%;%PATH%`
    * In project root `vcpkg new --application`
        * In `vcpkg-configuration.json`, the `baseline` in `default-registry` is the HEAD commit of the vcpkg registry at the time running `vcpkg new --application`
    * The `CMakePresets.json` in this guide has `"generator": "Ninja",` which should be replaced by the default generator in the current platform
        * `cmake --help` to check

### Linux Setup (Manual)
* Install vcpkg:
    1. Clone the repository: `git clone https://github.com/Microsoft/vcpkg.git ~/vcpkg`
    2. Bootstrap vcpkg: `cd ~/vcpkg && ./bootstrap-vcpkg.sh`
    3. Set the VCPKG_ROOT environment variable: `export VCPKG_ROOT=~/vcpkg`
    4. Add to your shell profile for persistence: `echo 'export VCPKG_ROOT=~/vcpkg' >> ~/.bashrc`
    5. Reload your shell: `source ~/.bashrc`
* In project root, initialize vcpkg for the application: `~/vcpkg/vcpkg new --application`
    * This updates `vcpkg-configuration.json` with the current baseline.
* The CMake preset "vcpkg-linux" uses "Unix Makefiles" generator, which is suitable for Linux. If you prefer Ninja, install it (`sudo apt install ninja-build`) and update the preset accordingly.

* To configure cmake and build and run gtest: 
    * Run `cnb` if not using VS Code,
        * Comment out `cmake --preset=vcpkg` to skip repeated config step
        * `cmake --preset=vcpkg` does what `cmake -S . -B build` does which is to configure cmake
        * `cd build & ctest` also runs the test but I like gtest output format more
        * CTest looks for `CTestTestfile.cmake` which is in `build`, as CTest is included and enabled in project root's `CMakeLists.txt`
    * `F5` if using VS Code
        * In `.vscode/launch.json`, use `"preLaunchTask": "CMake: build"` instead of `"preLaunchTask": "CMake: config and build"` to skip repeated config step
    * When to reconfigured: 
        * New cpp/h files added
        * `build` folder deleted, clean rebuild
* `vcpkg add port fmt` to add the `fmt` library to C++ dependencies

## Python Development

* `poetry shell` to create/activate venv for the project
    * This requires `poetry` and `poetry-plugin-shell` pip installed in the system
* `poetry install` to install packages as specified in `pyproject.toml`
* `poetry add numpy` to add `numpy` to Python dependencies
* `poetry build` to build wheel
* Run `update_package.bat` to pip uninstall and pip install the dcc package in the project venv

## Notes

* Currently this project has an examples folder compiled but the executable is not run by `cnb.bat` nor `.vscode/launch.json`
* AI recommends to keep both examples and docs folders and have docs reference examples so that docs is synced
    * Look into sphinx `literalinclude` and `sphinx-gallery`
    * Examples can be smoked-tested in CI (build and optionally run with a CMake toggle `BUILD_EXAMPLES`) to ensure docs stay accurate
* TODO: jupyter notebook demo, sphinx docs
* TODO: Is `.vscode/c_cpp_properties.json` needed in order for IntelliSense to work properly? That's not the case for dlc
* TODO: After poetry upgrade, run `poetry config --migrate` to fix `pyproject.toml` for broken projects
* TODO: Add test case and set up a sanitizer build target in CMake so that below will break due to out-of-bound read (UB). Compile with the sanitizer flag `ASan` (AddressSanitizer) and the build will error out on out-of-bound read
```cpp
void Vector::PushBack(int elem) {
  Resize(++size_);
  data_[size_ - 1] = elem;
}
```

## List of Vector's Member Functions

* 要照順序寫才能直接看 git diff 對答案
* 所有用到 private member variables 時也照 `data_`，`size_`，`capacity_` 的順序
* Constructors
    * `Vector()`
    * `Vector(int)`
    * Copy constructor
    * Move constructor
* Destructor
* class iterator
    * Constructor
    * Destructor?
    * operators `*`, `->`, `++`, `++(int)`, `==`, `!=`
* begin
* end
* Print
* Size
* Resize
* PushBack
* Copy assignment
* Move assignment
* operator[]

## Notes on the Vector Class

* Initialize every member either in-class (preferred) or in every constructor
* Any single-argument constructor that acts as a type conversion should be explicit unless you intentionally want implicit conversion. For iterators, pointer-to-iterator conversion should never be implicit. What could happen: 
```cpp
void EraseAt(Vector::Iterator it);   // expects iterator into Vector
void EraseAt(int index);             // expects index

int* p = new int(42);
EraseAt(p); // Wanted to say EraseAt(42) but mistakenly say EraseAt(p). If Iterator(int*) is NOT explicit, this will call EraseAt(Iterator)
```
* It's pointless to const a by-value argument as it will make a copy
* `other.size_ = 0` and `other.capacity_ = 0` are still recommended or otherwise when calling other functions like `Resize` on a supposedly hollow object it might break
* Best practice implementing `Vector::Iterator::operator++(int)` is to use `++(*this)`, reusing `Vector::Iterator::operator++()` so that the logic stays in one place
* Reallocation invalidates the iterator. See below example. `std::vector` has the same issue too. It's user's responsibility not to use invalidated iterators. `std::vector` provides `reserve()` to pre-allocate space (prevent reallocation)
```cpp
Vector v;  // capacity_ = 10 by default
v.PushBack(1);
v.PushBack(2);
v.PushBack(3);
// Now size_ = 3, capacity_ = 10 - okay so far

Vector::Iterator it = v.begin();
// it.ptr_ points to v.data_[0]

// Fill up to cause reallocation (capacity becomes 10)
for (int i = 4; i <= 10; ++i) {
  v.PushBack(i);
}
// size_ = 10, capacity_ = 10, no reallocation yet

// THIS push causes reallocation:
v.PushBack(11);  // size_ (10) == capacity_ (10), so:
                 // 1. Allocate new array with capacity_ = 20
                 // 2. Copy old data to new array
                 // 3. delete[] old array  ← OLD ARRAY DELETED!
                 // 4. data_ = new array

// Now it.ptr_ still points to the OLD deleted array!
std::cout << *it;  // Undefined behavior! Crashes or garbage value
```
* I keep forgetting `delete[] data_` in move assignment! 
* Mysterious error: I forgot to const `Iterator` member functions and `PushBack` breaks