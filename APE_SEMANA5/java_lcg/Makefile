JAVAC = javac
JAVA = java
SRC = src/LCGGenerator.java src/Main.java src/ComparatorLCG.java

all:
	mkdir -p bin
	$(JAVAC) -d bin $(SRC)

run: all
	cd bin && $(JAVA) Main

compare: all
	cd bin && $(JAVA) ComparatorLCG

clean:
	rm -rf bin
