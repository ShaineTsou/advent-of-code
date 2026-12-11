const fs = require('fs')

fs.readFile('../inputs/day1.txt', (err, data) => {
    const ids = data.toString()
    const idsArr = ids.split(/\r?\n/)

    const idCountMap = {}

    // Count ids
    for (let id of idsArr) {
        if (idCountMap[id]) {
            idCountMap[id]++
        } else {
            idCountMap[id] = 1
        }
    }

    // Sort idsArr in ascending order
    const sortedIds = Object.entries(idCountMap).sort(([, a], [, b]) => b - a)

    // Part 1: Identify the three most common IDs in the list
    const answerPart1 = sortedIds.slice(0, 3).reduce((acc, cur) => acc * parseInt(cur[0]), 1)
    console.log(`Part 1 Answer: ${answerPart1}`)

    // Part 2: Identify the three least common Ids in the list
    const idsLen = sortedIds.length
    const answerPart2 = sortedIds.slice(idsLen - 3, idsLen).reduce((acc, cur) => acc * parseInt(cur[0]), 1)
    console.log(`Part 2 Answer: ${answerPart2}`)
})
