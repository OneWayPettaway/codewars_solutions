#Solution: Even or Odd

function even_or_odd(number) {
  if (number % 2 === 0) {
        return "Even";
    } else {
        return "Odd";
    }
}


#Solution: Convert a Number to a String    

function numbertostring(num) {
    return num.toString();
}


#Solution: Remove String Spaces

function noSpace(x) {
    return x.replace(/ /g, "");
}

console.log(noSpace("8 j 8   mBliB8g  imjB8B8  jl  B"));
console.log(noSpace("8 8 Bi fk8h B 8 BB8B B B  B888 c hl8 BhB fd"));
console.log(noSpace("8aaaaa dddd r     "));


#Solution: Vowel Count

function getCount(str) {
    return (str.match(/[aeiou]/gi) || []).length;
}

console.log(getCount("hello"));
console.log(getCount("rhythm"));
console.log(getCount("AEIOUaeiou"));