class Snake{
    constructor(dim){
        this.grid = document.getElementById("grid")
        
        // build grid
        for(let i = 0; i < dim; i++){
            const row = document.createElement("div")
            row.className = "row"
            this.grid.appendChild(row)
            for(let j = 0; j < dim; j++){
                const cell = document.createElement("div")
                cell.className = "cell"
                row.appendChild(cell)
            }
        }
        
        this.gridDim = dim

        const centerIndex = Math.floor(dim/2)
        this.cmdQueue = []

        this.head = {
            cell: this.grid.children[centerIndex].children[centerIndex],
            x: centerIndex,
            y: centerIndex
        }

        this.tail = {
            cell: this.head.cell,
            x: centerIndex,
            y: centerIndex
        }

        this.head.cell.appendChild(this.#createCell(["snake", "head"]))

        this.directions = {
            "up": {x: 0, y: -1, angle: "0"},
            "right": {x: 1, y: 0, angle: "90"},
            "down": {x: 0, y: 1, angle: "180"},
            "left": {x: -1, y: 0, angle: "-90"},
        }

        this.pauseTolerance = 10
        this.pausedCount = this.pauseTolerance
        this.nextDirection = "up"
        this.score = 0
        this.ended = false

        this.updateGridEvent = setInterval(() => {
            if(this.pausedCount == this.pauseTolerance)
                return
            
            this.moveSnake(this.nextDirection)
        }, 1000)

        this.#generateFood()
    }

    #createCell(classes){
        const cell = document.createElement("div")
        classes.forEach(name => {
            cell.classList.add(name)            
        });

        return cell
    }

    updateCurDirection(cmd){
        if(cmd == "open" || cmd == "closed")
            return
        
        if(this.pausedCount < this.pauseTolerance)
            this.pausedCount = 0
        
        if(this.cmdQueue.length){
            const curDirX = this.directions[this.cmdQueue[this.cmdQueue.length-1]].x
            const curDirY = this.directions[this.cmdQueue[this.cmdQueue.length-1]].y
            if(curDirX == -this.directions[cmd].x && curDirY == -this.directions[cmd].y)
                return
        }

        this.nextDirection = cmd
    }

    moveSnake(headDirection){
        if(this.paused)
            return

        this.cmdQueue.push(headDirection)
        this.head.x = (this.head.x + this.directions[headDirection].x + this.gridDim) % this.gridDim
        this.head.y = (this.head.y + this.directions[headDirection].y + this.gridDim) % this.gridDim

        this.head.cell.children[0].classList.remove("head")
        this.head.cell.style = ""
        this.head.cell = this.grid.children[this.head.y].children[this.head.x]
        this.head.cell.style = "transform: rotate(" + this.directions[headDirection].angle + "deg)"
        
        const nextCellContent = this.head.cell.children[0]
        if(nextCellContent != undefined && this.head.cell != this.tail.cell){
            if(nextCellContent.classList.contains("snake"))
                this.#gameOver()

            if(nextCellContent.classList.contains("food")){
                nextCellContent.classList.remove("food")
                nextCellContent.classList.add("snake", "head")
                this.#increaseScore()
                this.#checkWin()
                this.#generateFood()
            }

            return 
        }

        this.tail.cell.textContent = ""
        const tailDirection = this.cmdQueue.shift()
        this.tail.x = (this.tail.x + this.directions[tailDirection].x + this.gridDim) % this.gridDim
        this.tail.y = (this.tail.y + this.directions[tailDirection].y + this.gridDim) % this.gridDim
        this.tail.cell = this.grid.children[this.tail.y].children[this.tail.x]

        this.head.cell.appendChild(this.#createCell(["snake", "head"]))
    }

    pause(gesture){
        if(this.pausedCount >= this.pauseTolerance){    
            document.getElementById("pauseMsg").textContent = "paused"
            return
        }
        
        if(gesture == "closed")
            this.pausedCount++
    }

    unpause(gesture){
        if(this.pausedCount >= 0 && this.pausedCount < this.pauseTolerance){    
            document.getElementById("pauseMsg").textContent = ""
            return
        }

        if(gesture == "open")
            this.pausedCount--
    }

    #generateFood(){
        while(true){
            const x = Math.floor(Math.random() * this.gridDim)
            const y = Math.floor(Math.random() * this.gridDim)
            
            const cell = this.grid.children[y].children[x]
            const cellContent = cell.children[0]
            if(cellContent != undefined)
                continue
            
            cell.appendChild(this.#createCell(["food"]))
            return
        }
    }

    #increaseScore(){
        this.score += 1
        document.getElementById("score").textContent = "score: " + this.score
    }

    #checkWin(){
        if(this.cmdQueue.length == this.gridDim * this.gridDim){
            document.getElementById("endMsg").textContent = "YOU WIN!!"
            clearInterval(this.updateGridEvent)
            this.ended = true
        }
    }
    
    #gameOver(){
        document.getElementById("endMsg").textContent = "GAME OVER"
        clearInterval(this.updateGridEvent)
        this.ended = true
    }
    
}