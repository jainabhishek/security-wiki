// Print the text of a PDF, one page after another. Uses Apple's PDFKit, so it
// needs no installed packages.
// Usage: swift tools/pdftext.swift <file.pdf> [first-page] [last-page]
import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count >= 2, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("usage: pdftext.swift <file.pdf> [first] [last]\n".data(using: .utf8)!)
    exit(2)
}
func pageArg(_ i: Int, _ fallback: Int) -> Int {
    guard args.count > i else { return fallback }
    guard let n = Int(args[i]), n >= 1 else {
        FileHandle.standardError.write("error: bad page number \(args[i])\n".data(using: .utf8)!)
        exit(2)
    }
    return n
}
let first = pageArg(2, 1)
let last = min(doc.pageCount, pageArg(3, doc.pageCount))
guard first <= last else {
    FileHandle.standardError.write("error: no pages in range \(first)-\(last) of \(doc.pageCount)\n".data(using: .utf8)!)
    exit(2)
}
print("[pages \(first)-\(last) of \(doc.pageCount)]")
for i in (first - 1)..<last {
    print("\n===== page \(i + 1) =====")
    let text = doc.page(at: i)?.string ?? ""
    if text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
        FileHandle.standardError.write("warning: page \(i + 1) has no text\n".data(using: .utf8)!)
    }
    print(text)
}
