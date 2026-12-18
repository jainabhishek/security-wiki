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
let first = args.count > 2 ? max(1, Int(args[2]) ?? 1) : 1
let last = args.count > 3 ? min(doc.pageCount, Int(args[3]) ?? doc.pageCount) : doc.pageCount
print("[pages \(first)-\(last) of \(doc.pageCount)]")
if first <= last {
    for i in (first - 1)..<last {
        print("\n===== page \(i + 1) =====")
        print(doc.page(at: i)?.string ?? "")
    }
}
